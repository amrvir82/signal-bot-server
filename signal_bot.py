"""
Daytrading-Signal-Bot fuer Capital.com
Schickt Push-Nachrichten (ntfy) aufs iPhone:
  KAUFEN mit Stop-Loss (SL) und Gewinnziel (TP), VERKAUFEN, abends Tagesbilanz.
Der Bot handelt NICHT selbst - er liest nur Kurse.

Befehle:
  python signal_bot.py              -> Bot dauerhaft laufen lassen
  python signal_bot.py --laufzeit 340 -> nur 340 Minuten laufen (fuer GitHub Actions)
  python signal_bot.py --testpush   -> Test-Nachricht schicken
  python signal_bot.py --suche Gold -> Capital.com-Kuerzel (Epic) finden
  python signal_bot.py --backtest   -> Strategie an den letzten Wochen testen

Strategie: STRATEGIE=ki (Standard) oder regeln. AUTO_TRADING=ja handelt selbst - nur im Demokonto!
Zugangsdaten kommen aus der Datei .env (siehe install.sh), nie in den Code schreiben!
"""

import argparse
import csv
import datetime
import json
import os
import pathlib
import time
import urllib.error
import urllib.parse
import urllib.request
from zoneinfo import ZoneInfo

import pandas as pd

import ki

# ================= Einstellungen =================
# Testsieger aus dem Backtest (21.09.-18.12.2026): Gold, 1 Stunde, KI long+short, Stop 2 / Ziel 4
SYMBOLE = ["GOLD"]                   # Capital.com-Epics, finden mit --suche
ZEITRAHMEN = "HOUR"                  # MINUTE_5, MINUTE_15, MINUTE_30, HOUR, HOUR_4
MINUTEN_PRO_KERZE = 60
NUR_INTRADAY = False                 # False = Positionen duerfen ueber Nacht laufen
MAX_HALTE_KERZEN = 24                # spaetestens nach 24 Kerzen (= 1 Tag) schliessen
LONG_UND_SHORT = True                # auch auf fallende Kurse setzen
KI_TRAININGS_FENSTER = 6             # ca. 8 Monate Stundenkerzen zum Lernen
UEBERNACHT_KOSTEN_PROZENT = 0.02

EMA_KURZ = 9
EMA_LANG = 21
RSI_PERIODE = 14
RSI_UEBERKAUFT = 70
ATR_PERIODE = 14
STOP_LOSS_IN_ATR = 2.0               # Stop-Loss = 2 x durchschnittliche Kerzengroesse vom Einstieg entfernt
GEWINNZIEL_IN_ATR = 4.0              # Gewinnziel = 4 x durchschnittliche Kerzengroesse
SPREAD_KOSTEN_PROZENT = 0.03         # grob geschaetzte Kosten pro Trade

ZEITZONE = ZoneInfo("Europe/Berlin")
HANDELS_START = datetime.time(9, 0)
LETZTER_EINSTIEG = datetime.time(20, 30)
HANDELS_ENDE = datetime.time(21, 30)  # dann: alles schliessen + Tagesbilanz
NUR_WOCHENTAGE = True

PRUEF_INTERVALL_SEKUNDEN = 60
ORDNER = pathlib.Path(__file__).resolve().parent
ZUSTANDS_DATEI = ORDNER / "bot_zustand.json"
PROTOKOLL_DATEI = ORDNER / "protokoll.csv"
NTFY_THEMA = os.environ.get("NTFY_THEMA", "")

STRATEGIE = os.environ.get("STRATEGIE", "ki")          # "ki" oder "regeln"
AUTO_TRADING = os.environ.get("AUTO_TRADING", "nein") == "ja"
POSITIONS_FAKTOR = float(os.environ.get("POSITIONS_FAKTOR", "1"))   # Vielfaches der Mindestgroesse (nur Demo)
EINSATZ_EURO = float(os.environ.get("EINSATZ_EURO", "0"))   # >0: Margin pro Trade hoechstens so viel (ersetzt den Faktor)
TAGES_VERLUST_LIMIT_PROZENT = 1.0     # nach so viel Verlust (Summe der Trades) keine neuen Kaeufe mehr
# =================================================

# Sicherung: automatisches Handeln ist nur im Demokonto erlaubt
if AUTO_TRADING and os.environ.get("CAPITAL_DEMO", "nein") != "ja":
    raise SystemExit("Abbruch: AUTO_TRADING ist nur mit CAPITAL_DEMO=ja (Demokonto) erlaubt.")


# ---------------- Capital.com ----------------
CAPITAL_SERVER = ("https://demo-api-capital.backend-capital.com"
                  if os.environ.get("CAPITAL_DEMO", "nein") == "ja"
                  else "https://api-capital.backend-capital.com")
capital_sitzung = {}
erlaubte_fenster_minuten = MINUTEN_PRO_KERZE * 1000   # wird automatisch verkleinert, falls Capital.com ablehnt


def capital_anfrage(pfad, methode="GET", daten=None, zusatz_header=None, nochmal_versuchen=True):
    header = {"Content-Type": "application/json", **capital_sitzung, **(zusatz_header or {})}
    anfrage = urllib.request.Request(
        CAPITAL_SERVER + pfad, method=methode, headers=header,
        data=json.dumps(daten).encode() if daten else None)
    try:
        with urllib.request.urlopen(anfrage, timeout=20) as antwort:
            return antwort.headers, json.loads(antwort.read() or b"{}")
    except urllib.error.HTTPError as fehler:
        # Sitzung abgelaufen -> neu einloggen und einmal wiederholen
        if fehler.code == 401 and nochmal_versuchen and pfad != "/api/v1/session":
            capital_sitzung.clear()
            capital_einloggen()
            return capital_anfrage(pfad, methode, daten, zusatz_header, nochmal_versuchen=False)
        raise RuntimeError(f"Capital.com {fehler.code}: {fehler.read().decode(errors='ignore')}")


def capital_einloggen():
    if capital_sitzung:
        return
    antwort_header, _ = capital_anfrage(
        "/api/v1/session", "POST",
        {"identifier": os.environ["CAPITAL_LOGIN"], "password": os.environ["CAPITAL_API_PASSWORT"]},
        {"X-CAP-API-KEY": os.environ["CAPITAL_API_KEY"]})
    capital_sitzung["CST"] = antwort_header["CST"]
    capital_sitzung["X-SECURITY-TOKEN"] = antwort_header["X-SECURITY-TOKEN"]


def maerkte_suchen(suchbegriff):
    capital_einloggen()
    _, ergebnis = capital_anfrage("/api/v1/markets?searchTerm=" + urllib.parse.quote(suchbegriff))
    for markt in ergebnis.get("markets", [])[:20]:
        print(f'{markt["epic"]:<15} {markt["instrumentName"]}')


marktinfos = {}


def marktinfo_laden(epic):
    """Mindestgroesse und Nachkommastellen eines Marktes (wird zwischengespeichert)."""
    if epic not in marktinfos:
        capital_einloggen()
        _, antwort = capital_anfrage(f"/api/v1/markets/{epic}")
        mindestgroesse = antwort.get("dealingRules", {}).get("minDealSize", {}).get("value", 1)
        nachkommastellen = antwort.get("snapshot", {}).get("decimalPlacesFactor", 2)
        margin_prozent = antwort.get("instrument", {}).get("marginFactor") or 5
        if antwort.get("instrument", {}).get("marginFactorUnit", "PERCENTAGE") != "PERCENTAGE":
            margin_prozent = 5
        marktinfos[epic] = {"mindestgroesse": mindestgroesse, "nachkommastellen": nachkommastellen,
                            "margin_prozent": float(margin_prozent)}
    return marktinfos[epic]


def order_eroeffnen(epic, position):
    """Kauft oder verkauft (Mindestgroesse x POSITIONS_FAKTOR) mit Stop-Loss und Gewinnziel beim Broker."""
    info = marktinfo_laden(epic)
    stellen = info["nachkommastellen"]
    groesse = round(info["mindestgroesse"] * POSITIONS_FAKTOR, 4)
    if EINSATZ_EURO > 0:
        # Margin = Kurs x Menge x Margin-%. Kurs ist in Dollar; da 1 EUR > 1 USD, bleibt die Margin unter EINSATZ_EURO.
        margin_pro_einheit = position["einstieg"] * info["margin_prozent"] / 100
        schritte = int(EINSATZ_EURO / margin_pro_einheit / info["mindestgroesse"])
        groesse = round(max(1, schritte) * info["mindestgroesse"], 4)
    position["groesse"] = groesse
    _, antwort = capital_anfrage("/api/v1/positions", "POST", {
        "epic": epic, "direction": "BUY" if position.get("richtung", 1) == 1 else "SELL", "size": groesse,
        "stopLevel": round(position["stop_loss"], stellen),
        "profitLevel": round(position["gewinnziel"], stellen)})
    time.sleep(1)
    _, bestaetigung = capital_anfrage(f"/api/v1/confirms/{antwort['dealReference']}")
    if bestaetigung.get("dealStatus") != "ACCEPTED":
        raise RuntimeError(f"Order abgelehnt: {bestaetigung.get('reason', bestaetigung)}")
    betroffene = bestaetigung.get("affectedDeals") or [{}]
    return betroffene[0].get("dealId") or bestaetigung.get("dealId")


def order_schliessen(deal_id):
    try:
        capital_anfrage(f"/api/v1/positions/{deal_id}", "DELETE")
    except RuntimeError as fehler:
        print(f"Schliessen nicht noetig/moeglich ({fehler})", flush=True)  # z.B. schon per SL/TP zu


def mittelkurs(preis):
    return (preis["bid"] + preis["ask"]) / 2


def kerzen_laden(epic, anzahl_fenster=1):
    """Holt Kerzen in Fenstern zu je max. 1000 Stueck (fuer den Backtest mehrere Fenster)."""
    capital_einloggen()
    global erlaubte_fenster_minuten
    alle_kerzen = []
    jetzt_utc = datetime.datetime.now(datetime.timezone.utc).replace(tzinfo=None)
    fruehester_zeitpunkt = jetzt_utc - datetime.timedelta(minutes=MINUTEN_PRO_KERZE * 1000 * anzahl_fenster)
    fenster_ende = jetzt_utc
    while fenster_ende > fruehester_zeitpunkt:
        fenster_start = max(fenster_ende - datetime.timedelta(minutes=erlaubte_fenster_minuten),
                            fruehester_zeitpunkt)
        pfad = (f"/api/v1/prices/{epic}?resolution={ZEITRAHMEN}&max=1000"
                f"&from={fenster_start:%Y-%m-%dT%H:%M:%S}&to={fenster_ende:%Y-%m-%dT%H:%M:%S}")
        try:
            _, ergebnis = capital_anfrage(pfad)
        except RuntimeError as fehler:
            # Capital.com erlaubt nur begrenzte Zeitraeume pro Abfrage -> Fenster halbieren
            if "max.daterange" in str(fehler) and erlaubte_fenster_minuten > MINUTEN_PRO_KERZE * 4:
                erlaubte_fenster_minuten //= 2
                continue
            if "prices.not.found" in str(fehler):     # z.B. Wochenende ohne Kerzen
                ergebnis = {}
            else:
                raise
        alle_kerzen = ergebnis.get("prices", []) + alle_kerzen
        fenster_ende = fenster_start
    zeilen = []
    for kerze in alle_kerzen:
        zeilen.append({
            "zeit": pd.Timestamp(kerze["snapshotTimeUTC"], tz="UTC").tz_convert(ZEITZONE),
            "hoch": mittelkurs(kerze["highPrice"]),
            "tief": mittelkurs(kerze["lowPrice"]),
            "schluss": mittelkurs(kerze["closePrice"]),
        })
    tabelle = pd.DataFrame(zeilen).drop_duplicates("zeit").set_index("zeit").sort_index()
    return tabelle


# ---------------- Strategie ----------------
def indikatoren_berechnen(tabelle):
    tabelle = tabelle.copy()
    tabelle["ema_kurz"] = tabelle["schluss"].ewm(span=EMA_KURZ, adjust=False).mean()
    tabelle["ema_lang"] = tabelle["schluss"].ewm(span=EMA_LANG, adjust=False).mean()

    kursaenderung = tabelle["schluss"].diff()
    durchschnitt_gewinn = kursaenderung.clip(lower=0).ewm(alpha=1 / RSI_PERIODE, adjust=False).mean()
    durchschnitt_verlust = (-kursaenderung.clip(upper=0)).ewm(alpha=1 / RSI_PERIODE, adjust=False).mean()
    tabelle["rsi"] = 100 - 100 / (1 + durchschnitt_gewinn / durchschnitt_verlust)

    vorheriger_schluss = tabelle["schluss"].shift(1)
    kerzen_spanne = pd.concat([tabelle["hoch"] - tabelle["tief"],
                               (tabelle["hoch"] - vorheriger_schluss).abs(),
                               (tabelle["tief"] - vorheriger_schluss).abs()], axis=1).max(axis=1)
    tabelle["atr"] = kerzen_spanne.ewm(alpha=1 / ATR_PERIODE, adjust=False).mean()

    trend_oben = tabelle["ema_kurz"] > tabelle["ema_lang"]
    tabelle["kreuzt_hoch"] = trend_oben & ~trend_oben.shift(1, fill_value=False)
    tabelle["kreuzt_runter"] = ~trend_oben & trend_oben.shift(1, fill_value=False)
    return tabelle


def ist_einstiegszeit(zeitpunkt):
    if NUR_WOCHENTAGE and zeitpunkt.weekday() >= 5:
        return False
    if not NUR_INTRADAY:
        return True
    return HANDELS_START <= zeitpunkt.time() <= LETZTER_EINSTIEG


def ist_kaufsignal(kerze):
    return bool(kerze["kreuzt_hoch"]) and kerze["rsi"] < RSI_UEBERKAUFT


ki_modelle = {}   # pro Symbol: (Datum, Modell fuer Kauf, Modell fuer Leerverkauf) - einmal am Tag neu trainiert


def ki_modelle_holen(symbol, heute):
    gespeichert = ki_modelle.get(symbol)
    if gespeichert and gespeichert[0] == heute:
        return gespeichert[1], gespeichert[2]
    print(f"Trainiere KI fuer {symbol} ...", flush=True)
    historie = indikatoren_berechnen(kerzen_laden(symbol, anzahl_fenster=KI_TRAININGS_FENSTER))
    merkmale = ki.merkmale_berechnen(historie)
    modelle = []
    for richtung in (1, -1):
        ergebnis, _ = ki.ergebnisse_simulieren(historie, richtung, STOP_LOSS_IN_ATR, GEWINNZIEL_IN_ATR,
                                               MAX_HALTE_KERZEN, NUR_INTRADAY, HANDELS_ENDE,
                                               SPREAD_KOSTEN_PROZENT, UEBERNACHT_KOSTEN_PROZENT)
        modelle.append(ki.modell_trainieren(merkmale, ergebnis, 0.0))   # Kosten sind schon abgezogen
    ki_modelle[symbol] = (heute, modelle[0], modelle[1])
    return modelle[0], modelle[1]


def ki_signal(symbol, tabelle, jetzt):
    """Gibt (Richtung oder None, Wahrscheinlichkeit) fuer die letzte fertige Kerze zurueck.
    Richtung: 1 = kaufen (long), -1 = leerverkaufen (short)."""
    modell_long, modell_short = ki_modelle_holen(symbol, jetzt.strftime("%Y-%m-%d"))
    merkmals_zeile = ki.merkmale_berechnen(tabelle).iloc[-2]
    chance_long = ki.kauf_wahrscheinlichkeit(modell_long, merkmals_zeile)
    chance_short = ki.kauf_wahrscheinlichkeit(modell_short, merkmals_zeile) if LONG_UND_SHORT else 0.0
    print(f"{jetzt:%d.%m. %H:%M} {symbol} Kerze {merkmals_zeile.name:%H:%M} | Kurs {tabelle['schluss'].iloc[-2]:.2f} | "
          f"KI Kauf {chance_long:.0%}, Short {chance_short:.0%} (Schwelle {ki.KI_SCHWELLE:.0%})", flush=True)
    if chance_long >= ki.KI_SCHWELLE and chance_long >= chance_short:
        return 1, chance_long
    if chance_short >= ki.KI_SCHWELLE and chance_short > chance_long:
        return -1, chance_short
    return None, max(chance_long, chance_short)


def neue_position(kerze, richtung=1):
    einstieg = kerze["schluss"]
    return {
        "richtung": richtung,
        "einstieg": einstieg,
        "stop_loss": einstieg - richtung * STOP_LOSS_IN_ATR * kerze["atr"],
        "gewinnziel": einstieg + richtung * GEWINNZIEL_IN_ATR * kerze["atr"],
        "einstiegs_kerze": str(kerze.name),
    }


def ausstieg_pruefen(position, kerzen_seit_einstieg, letzte_fertige_kerze, jetzt):
    """Gibt (Grund, Kurs) zurueck oder None. Stop-Loss wird zuerst geprueft (vorsichtig)."""
    richtung = position.get("richtung", 1)
    if len(kerzen_seit_einstieg):
        tiefster, hoechster = kerzen_seit_einstieg["tief"].min(), kerzen_seit_einstieg["hoch"].max()
        if (richtung == 1 and tiefster <= position["stop_loss"]) or (richtung == -1 and hoechster >= position["stop_loss"]):
            return "STOP-LOSS", position["stop_loss"]
        if (richtung == 1 and hoechster >= position["gewinnziel"]) or (richtung == -1 and tiefster <= position["gewinnziel"]):
            return "ZIEL ERREICHT", position["gewinnziel"]
    if STRATEGIE == "ki":
        if letzte_fertige_kerze is not None and len(kerzen_seit_einstieg) > MAX_HALTE_KERZEN:
            return "ZEITLIMIT", letzte_fertige_kerze["schluss"]
    elif letzte_fertige_kerze is not None and bool(letzte_fertige_kerze["kreuzt_runter"]):
        return "VERKAUFEN", letzte_fertige_kerze["schluss"]
    if NUR_INTRADAY and jetzt.time() >= HANDELS_ENDE:
        return "HANDELSSCHLUSS", None
    return None


def ergebnis_in_prozent(position, ausstiegskurs):
    richtung = position.get("richtung", 1)
    return richtung * (ausstiegskurs / position["einstieg"] - 1) * 100 - SPREAD_KOSTEN_PROZENT


# ---------------- Push & Protokoll ----------------
def push_senden(titel, nachricht, tags="chart_with_upwards_trend"):
    if not NTFY_THEMA:
        print("NTFY_THEMA fehlt in .env")
        return
    anfrage = urllib.request.Request(
        f"https://ntfy.sh/{NTFY_THEMA}", data=nachricht.encode("utf-8"),
        headers={"Title": titel, "Priority": "high", "Tags": tags})
    urllib.request.urlopen(anfrage, timeout=10)


def protokoll_schreiben(symbol, position, grund, ausstiegskurs, prozent):
    neue_datei = not PROTOKOLL_DATEI.exists()
    with open(PROTOKOLL_DATEI, "a", newline="") as datei:
        schreiber = csv.writer(datei, delimiter=";")
        if neue_datei:
            schreiber.writerow(["datum", "symbol", "richtung", "einstieg", "ausstieg", "grund", "ergebnis_prozent"])
        schreiber.writerow([datetime.datetime.now(ZEITZONE).strftime("%Y-%m-%d %H:%M"), symbol,
                            "long" if position.get("richtung", 1) == 1 else "short",
                            f"{position['einstieg']:.2f}", f"{ausstiegskurs:.2f}", grund, f"{prozent:.2f}"])


def tagesbilanz_senden():
    ergebnisse = heutige_ergebnisse()
    if not ergebnisse:
        push_senden("Tagesbilanz", "Heute keine Trades.", "bar_chart")
        return
    gewinner = sum(1 for wert in ergebnisse if wert > 0)
    push_senden("Tagesbilanz",
                f"{len(ergebnisse)} Trades, {gewinner} im Plus | Summe {sum(ergebnisse):+.2f} %", "bar_chart")


def heutige_ergebnisse():
    heute = datetime.datetime.now(ZEITZONE).strftime("%Y-%m-%d")
    ergebnisse = []
    if PROTOKOLL_DATEI.exists():
        with open(PROTOKOLL_DATEI) as datei:
            for zeile in csv.DictReader(datei, delimiter=";"):
                if zeile["datum"].startswith(heute):
                    ergebnisse.append(float(zeile["ergebnis_prozent"]))
    return ergebnisse


# ---------------- Live-Betrieb ----------------
def zustand_laden():
    if ZUSTANDS_DATEI.exists():
        return json.loads(ZUSTANDS_DATEI.read_text())
    return {"positionen": {}, "letzte_kerze": {}, "tagesabschluss": ""}


def zustand_speichern(zustand):
    ZUSTANDS_DATEI.write_text(json.dumps(zustand, indent=2))


def symbol_pruefen(symbol, zustand, jetzt):
    tabelle = indikatoren_berechnen(kerzen_laden(symbol))
    letzte_fertige_kerze = tabelle.iloc[-2]          # letzte Zeile ist die noch offene Kerze
    position = zustand["positionen"].get(symbol)

    neue_fertige_kerze = zustand["letzte_kerze"].get(symbol) != str(letzte_fertige_kerze.name)
    zustand["letzte_kerze"][symbol] = str(letzte_fertige_kerze.name)

    if position:
        kerzen_seit_einstieg = tabelle[tabelle.index > pd.Timestamp(position["einstiegs_kerze"])]
        ausstieg = ausstieg_pruefen(position, kerzen_seit_einstieg,
                                    letzte_fertige_kerze if neue_fertige_kerze else None, jetzt)
        if ausstieg:
            grund, ausstiegskurs = ausstieg
            if ausstiegskurs is None:
                ausstiegskurs = tabelle["schluss"].iloc[-1]
            prozent = ergebnis_in_prozent(position, ausstiegskurs)
            if AUTO_TRADING and position.get("deal_id"):
                order_schliessen(position["deal_id"])
            push_senden(f"{'DEMO ' if AUTO_TRADING else ''}{grund}: {symbol} {'geschlossen' if AUTO_TRADING else 'schliessen'}",
                        f"Kurs {ausstiegskurs:.2f} | Ergebnis {prozent:+.2f} %",
                        "white_check_mark" if prozent > 0 else "red_circle")
            protokoll_schreiben(symbol, position, grund, ausstiegskurs, prozent)
            del zustand["positionen"][symbol]
        return

    if not (neue_fertige_kerze and ist_einstiegszeit(jetzt)):
        return
    if sum(heutige_ergebnisse()) <= -TAGES_VERLUST_LIMIT_PROZENT:
        return                                       # Tageslimit erreicht -> heute nichts Neues
    if STRATEGIE == "ki":
        richtung, wahrscheinlichkeit = ki_signal(symbol, tabelle, jetzt)
        zusatz = f" | KI {wahrscheinlichkeit:.0%}"
    else:
        richtung, zusatz = (1 if ist_kaufsignal(letzte_fertige_kerze) else None), ""
    if richtung is None:
        return
    position = neue_position(letzte_fertige_kerze, richtung)
    if AUTO_TRADING:
        position["deal_id"] = order_eroeffnen(symbol, position)
    zustand["positionen"][symbol] = position
    aktion = "KAUFEN" if richtung == 1 else "SHORT (auf fallende Kurse)"
    push_senden(f"{'DEMO-ORDER ' if AUTO_TRADING else ''}{aktion}: {symbol}",
                f"Kurs {position['einstieg']:.2f} | SL {position['stop_loss']:.2f} | "
                f"TP {position['gewinnziel']:.2f}{zusatz}"
                + (f" | Menge {position['groesse']}" if AUTO_TRADING else ""),
                "green_circle" if richtung == 1 else "orange_circle")


def dauerbetrieb(laufzeit_minuten=None):
    """Laeuft endlos (Server) oder fuer eine begrenzte Zeit (GitHub Actions, max. 6 h pro Job)."""
    zustand = zustand_laden()
    startzeit = time.time()
    jetzt = datetime.datetime.now(ZEITZONE)
    if laufzeit_minuten and (jetzt - datetime.timedelta(minutes=15)).time() >= HANDELS_ENDE:
        print("Handelstag schon vorbei, starte nicht.", flush=True)   # verspaeteter Start am Abend
        return
    print("Bot laeuft.", flush=True)
    if laufzeit_minuten:   # Lebenszeichen zu Beginn jeder Schicht
        offene = ", ".join(f"{symbol} {'long' if pos.get('richtung', 1) == 1 else 'short'}"
                           for symbol, pos in zustand["positionen"].items()) or "keine"
        try:
            push_senden("Bot aktiv", f"Schicht gestartet ({'DEMO' if AUTO_TRADING else 'nur Signale'}) | "
                                     f"{', '.join(SYMBOLE)} {ZEITRAHMEN} | offene Positionen: {offene}", "robot")
        except Exception as fehler:
            print(f"Push fehlgeschlagen: {fehler}", flush=True)
    while True:
        if laufzeit_minuten and time.time() - startzeit > laufzeit_minuten * 60:
            print("Laufzeit erreicht, beende.", flush=True)
            break
        jetzt = datetime.datetime.now(ZEITZONE)
        for symbol in SYMBOLE:
            try:
                symbol_pruefen(symbol, zustand, jetzt)
            except Exception as fehler:
                print(f"{jetzt:%H:%M} Fehler bei {symbol}: {fehler}", flush=True)
        heute = jetzt.strftime("%Y-%m-%d")
        if jetzt.time() >= HANDELS_ENDE and zustand["tagesabschluss"] != heute:
            if not (NUR_WOCHENTAGE and jetzt.weekday() >= 5):
                tagesbilanz_senden()
            zustand["tagesabschluss"] = heute
        zustand_speichern(zustand)
        handelstag_vorbei = (jetzt + datetime.timedelta(minutes=-15)).time() >= HANDELS_ENDE
        if laufzeit_minuten and handelstag_vorbei:
            print("Handelstag vorbei, beende.", flush=True)
            break
        time.sleep(PRUEF_INTERVALL_SEKUNDEN)


# ---------------- Backtest ----------------
def backtest(symbol):
    tabelle = indikatoren_berechnen(kerzen_laden(symbol, anzahl_fenster=4))
    position, ergebnisse = None, []
    for zeitpunkt, kerze in tabelle.iloc[EMA_LANG:].iterrows():
        if position:
            ausstieg = ausstieg_pruefen(position, tabelle.loc[[zeitpunkt]], kerze, zeitpunkt.to_pydatetime())
            if ausstieg:
                grund, ausstiegskurs = ausstieg
                ergebnisse.append(ergebnis_in_prozent(position, ausstiegskurs or kerze["schluss"]))
                position = None
        elif ist_einstiegszeit(zeitpunkt) and ist_kaufsignal(kerze):
            position = neue_position(kerze)
    tage = (tabelle.index[-1] - tabelle.index[0]).days
    if not ergebnisse:
        print(f"{symbol}: keine Trades in {tage} Tagen")
        return
    gewinner = sum(1 for wert in ergebnisse if wert > 0)
    print(f"{symbol} ({tage} Tage): {len(ergebnisse)} Trades, {gewinner / len(ergebnisse) * 100:.0f} % Gewinner, "
          f"Summe {sum(ergebnisse):+.2f} %, schlechtester Trade {min(ergebnisse):+.2f} %")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--backtest", action="store_true")
    parser.add_argument("--testpush", action="store_true")
    parser.add_argument("--suche", metavar="BEGRIFF")
    parser.add_argument("--laufzeit", type=int, metavar="MINUTEN", help="nach X Minuten beenden (GitHub)")
    argumente = parser.parse_args()

    if argumente.suche:
        maerkte_suchen(argumente.suche)
    elif argumente.backtest:
        for symbol in SYMBOLE:
            backtest(symbol)
    elif argumente.testpush:
        push_senden("Test", "Signal-Bot laeuft!")
        print("Push gesendet.")
    else:
        dauerbetrieb(argumente.laufzeit)
