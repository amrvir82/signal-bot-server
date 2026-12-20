"""
Backtest-Suite: testet viele Varianten mit echten Capital.com-Kursen.

Getestet wird jede Kombination aus
  - Markt:       alle SYMBOLE aus signal_bot.py
  - Zeitrahmen:  15 Minuten, 1 Stunde, 4 Stunden
  - Stop/Ziel:   verschiedene Vielfache der durchschnittlichen Kerzengroesse (ATR)
  - Strategie:   Regel-Bot (EMA-Kreuzung) long / short / beides, KI long / beides, "immer kaufen"
Die KI wird ehrlich getestet (Walk-Forward: nur mit aelteren Daten trainiert).
Kosten: Spread pro Trade + Uebernachtgebuehr pro Nacht.

Ergebnis: backtest_bericht.md (+ Kurzfassung als Push aufs iPhone)
Aufruf:   python backtest_suite.py
"""

import os

import numpy as np
import pandas as pd

import ki
import signal_bot as bot

ZEITRAHMEN_LISTE = [
    # (Capital.com-Name, Minuten pro Kerze, Anzahl Abfragefenster, max. Haltedauer in Kerzen, nur Intraday?)
    ("MINUTE_15", 15, 18, 16, True),     # ca. 6 Monate Daten, max. 4 Stunden halten, abends schliessen
    ("HOUR", 60, 6, 24, False),          # ca. 8 Monate Daten, max. 1 Tag halten
    ("HOUR_4", 240, 3, 30, False),       # ca. 1,4 Jahre Daten, max. 5 Tage halten
]
STOP_ZIEL_KOMBINATIONEN = [(1.5, 2.0), (1.0, 3.0), (2.0, 4.0), (1.5, 4.5)]
UEBERNACHT_KOSTEN_PROZENT = 0.02          # grobe Schaetzung pro Nacht (CFD-Finanzierung)
KI_SCHWELLEN = [0.55, 0.60]
TESTZEITRAUM_TAGE = 90                    # ausgewertet werden nur die letzten 3 Monate
ANZAHL_TESTABSCHNITTE = 3                 # KI wird vor jedem Testmonat neu trainiert (nur mit aelteren Daten)
MINDEST_TRADES = 30


def ergebnisse_simulieren(tabelle, richtung, stop_in_atr, ziel_in_atr, max_kerzen, nur_intraday):
    """Fuer jede Kerze: Ergebnis in % (nach Kosten), wenn man zum Schlusskurs einsteigt.
    richtung: +1 = Kauf (long), -1 = Leerverkauf (short)."""
    schluss = tabelle["schluss"].to_numpy()
    hoch = tabelle["hoch"].to_numpy()
    tief = tabelle["tief"].to_numpy()
    atr = tabelle["atr"].to_numpy()
    tage = tabelle.index.normalize()
    tag_nummer = np.asarray((tage - tage[0]).days)
    uhrzeiten = np.array([zeitpunkt.time() for zeitpunkt in tabelle.index])
    anzahl = len(tabelle)
    ergebnis = np.full(anzahl, np.nan)
    ausstieg_index = np.full(anzahl, -1)

    for einstieg_index in range(anzahl - 1):
        if np.isnan(atr[einstieg_index]):
            continue
        einstieg = schluss[einstieg_index]
        abstand_stop = stop_in_atr * atr[einstieg_index]
        abstand_ziel = ziel_in_atr * atr[einstieg_index]
        stop_loss = einstieg - richtung * abstand_stop
        gewinnziel = einstieg + richtung * abstand_ziel
        ausstiegskurs, letzte_kerze, abgeschnitten = None, einstieg_index, False
        letzte_erlaubte = einstieg_index + max_kerzen
        if letzte_erlaubte >= anzahl:
            letzte_erlaubte, abgeschnitten = anzahl - 1, True
        for kerze in range(einstieg_index + 1, letzte_erlaubte + 1):
            if nur_intraday and (tag_nummer[kerze] != tag_nummer[einstieg_index]
                                 or uhrzeiten[kerze] >= bot.HANDELS_ENDE):
                abgeschnitten = False
                break
            letzte_kerze = kerze
            if richtung == 1:
                if tief[kerze] <= stop_loss:
                    ausstiegskurs = stop_loss
                    break
                if hoch[kerze] >= gewinnziel:
                    ausstiegskurs = gewinnziel
                    break
            else:
                if hoch[kerze] >= stop_loss:
                    ausstiegskurs = stop_loss
                    break
                if tief[kerze] <= gewinnziel:
                    ausstiegskurs = gewinnziel
                    break
        if letzte_kerze == einstieg_index or (ausstiegskurs is None and abgeschnitten):
            continue                                   # nicht auswertbar (Datenende / kein Handel mehr)
        if ausstiegskurs is None:
            ausstiegskurs = schluss[letzte_kerze]
        naechte = tag_nummer[letzte_kerze] - tag_nummer[einstieg_index]
        ergebnis[einstieg_index] = (richtung * (ausstiegskurs / einstieg - 1) * 100
                                    - bot.SPREAD_KOSTEN_PROZENT - naechte * UEBERNACHT_KOSTEN_PROZENT)
        ausstieg_index[einstieg_index] = letzte_kerze
    return ergebnis, ausstieg_index


def trades_auswaehlen(kandidaten_long, kandidaten_short, ergebnis_long, ergebnis_short,
                      ausstieg_long, ausstieg_short):
    """Geht die Kerzen der Reihe nach durch; neuer Trade erst nach dem Ausstieg des alten."""
    ergebnisse, frei_ab = [], -1
    kandidaten = np.where(kandidaten_long | kandidaten_short)[0]
    for index in kandidaten:
        if index <= frei_ab:
            continue
        if kandidaten_long[index] and not np.isnan(ergebnis_long[index]):
            ergebnisse.append(ergebnis_long[index])
            frei_ab = ausstieg_long[index]
        elif kandidaten_short[index] and not np.isnan(ergebnis_short[index]):
            ergebnisse.append(ergebnis_short[index])
            frei_ab = ausstieg_short[index]
    return np.array(ergebnisse)


def kennzahlen(ergebnisse):
    if len(ergebnisse) == 0:
        return {"trades": 0, "treffer": 0.0, "summe": 0.0, "schnitt": 0.0, "rueckgang": 0.0, "profitfaktor": 0.0}
    verlauf = np.cumsum(ergebnisse)
    hoechststand = np.maximum.accumulate(np.concatenate([[0.0], verlauf]))[1:]
    gewinne = ergebnisse[ergebnisse > 0].sum()
    verluste = -ergebnisse[ergebnisse < 0].sum()
    return {"trades": len(ergebnisse), "treffer": float(np.mean(ergebnisse > 0) * 100),
            "summe": float(verlauf[-1]), "schnitt": float(np.mean(ergebnisse)),
            "rueckgang": float(np.max(hoechststand - verlauf)),
            "profitfaktor": float(gewinne / verluste) if verluste > 0 else 99.0}


def ki_wahrscheinlichkeiten(merkmale, ergebnis, gueltig_positionen, abschnitte, max_kerzen):
    """Walk-Forward: fuer jeden Testabschnitt ein Modell nur aus den Daten davor."""
    wahrscheinlichkeit = np.zeros(len(merkmale))
    for nummer in range(1, len(abschnitte)):   # Abschnitt 0 ist reines Trainingsmaterial
        training = np.concatenate(abschnitte[:nummer])[:-max_kerzen]   # Luecke gegen Datenleck
        test = abschnitte[nummer]
        training = training[~np.isnan(ergebnis[training])]
        if len(training) < 300 or len(test) == 0:
            continue
        ziel = (ergebnis[training] > 0).astype(int)
        if ziel.min() == ziel.max():
            continue
        modell = ki.modell_erstellen()
        modell.fit(merkmale.iloc[training], ziel)
        wahrscheinlichkeit[test] = modell.predict_proba(merkmale.iloc[test])[:, 1]
    return wahrscheinlichkeit


def zeitrahmen_testen(symbol, zeitrahmen, minuten, anzahl_fenster, max_kerzen, nur_intraday):
    bot.ZEITRAHMEN = zeitrahmen
    bot.MINUTEN_PRO_KERZE = minuten
    bot.erlaubte_fenster_minuten = minuten * 1000
    tabelle = bot.indikatoren_berechnen(bot.kerzen_laden(symbol, anzahl_fenster=anzahl_fenster))
    merkmale = ki.merkmale_berechnen(tabelle)

    if nur_intraday:
        einstieg_erlaubt = np.array([bot.ist_einstiegszeit(zeitpunkt) for zeitpunkt in tabelle.index])
    else:
        einstieg_erlaubt = np.asarray(tabelle.index.weekday < 5)
    rsi = tabelle["rsi"].to_numpy()
    regel_long = tabelle["kreuzt_hoch"].to_numpy() & (rsi < 70)
    regel_short = tabelle["kreuzt_runter"].to_numpy() & (rsi > 30)

    merkmale_gueltig = merkmale.notna().all(axis=1).to_numpy()
    gueltige_positionen = np.where(merkmale_gueltig)[0]
    testbeginn = tabelle.index[-1] - pd.Timedelta(days=TESTZEITRAUM_TAGE)
    ist_test = np.asarray(tabelle.index >= testbeginn)
    trainings_positionen = gueltige_positionen[~ist_test[gueltige_positionen]]
    test_teile = np.array_split(gueltige_positionen[ist_test[gueltige_positionen]], ANZAHL_TESTABSCHNITTE)
    abschnitte = [trainings_positionen, *test_teile]   # Abschnitt 0 = nur Training
    test_maske = np.zeros(len(tabelle), bool)
    test_maske[np.concatenate(abschnitte[1:])] = True
    basis = test_maske & einstieg_erlaubt
    nichts = np.zeros(len(tabelle), bool)

    test_positionen = np.where(test_maske)[0]
    kaufen_halten = (tabelle["schluss"].iloc[test_positionen[-1]]
                     / tabelle["schluss"].iloc[test_positionen[0]] - 1) * 100
    zeitraum = f"{tabelle.index[test_positionen[0]]:%d.%m.%y}-{tabelle.index[test_positionen[-1]]:%d.%m.%y}"

    zeilen = []
    for stop_atr, ziel_atr in STOP_ZIEL_KOMBINATIONEN:
        erg_long, aus_long = ergebnisse_simulieren(tabelle, 1, stop_atr, ziel_atr, max_kerzen, nur_intraday)
        erg_short, aus_short = ergebnisse_simulieren(tabelle, -1, stop_atr, ziel_atr, max_kerzen, nur_intraday)
        prob_long = ki_wahrscheinlichkeiten(merkmale, erg_long, gueltige_positionen, abschnitte, max_kerzen)
        prob_short = ki_wahrscheinlichkeiten(merkmale, erg_short, gueltige_positionen, abschnitte, max_kerzen)

        strategien = {
            "Regel long": (basis & regel_long, nichts),
            "Regel short": (nichts, basis & regel_short),
            "Regel long+short": (basis & regel_long, basis & regel_short),
            "Immer kaufen": (basis, nichts),
        }
        for schwelle in KI_SCHWELLEN:
            strategien[f"KI long {schwelle:.0%}"] = (basis & (prob_long >= schwelle), nichts)
            strategien[f"KI long+short {schwelle:.0%}"] = (
                basis & (prob_long >= schwelle) & (prob_long >= prob_short),
                basis & (prob_short >= schwelle) & (prob_short > prob_long))

        for name, (kandidaten_long, kandidaten_short) in strategien.items():
            ergebnisse = trades_auswaehlen(kandidaten_long, kandidaten_short,
                                           erg_long, erg_short, aus_long, aus_short)
            werte = kennzahlen(ergebnisse)
            werte.update({"markt": symbol, "zeitrahmen": zeitrahmen, "stop": stop_atr, "ziel": ziel_atr,
                          "strategie": name, "zeitraum": zeitraum, "kaufen_halten": kaufen_halten})
            zeilen.append(werte)
    return zeilen


def tabelle_formatieren(zeilen):
    text = ["| Markt | Zeitrahmen | Strategie | Stop/Ziel | Trades | Gewinner | Summe | pro Trade | Profitfaktor | groesster Rueckgang |",
            "|---|---|---|---|---|---|---|---|---|---|"]
    for zeile in zeilen:
        text.append(f"| {zeile['markt']} | {zeile['zeitrahmen']} | {zeile['strategie']} | {zeile['stop']}/{zeile['ziel']} | "
                    f"{zeile['trades']} | {zeile['treffer']:.0f} % | {zeile['summe']:+.1f} % | {zeile['schnitt']:+.3f} % | "
                    f"{zeile['profitfaktor']:.2f} | {zeile['rueckgang']:.1f} % |")
    return "\n".join(text)


def main():
    alle_zeilen, fehler_liste, vergleiche = [], [], []
    for symbol in bot.SYMBOLE:
        for zeitrahmen, minuten, fenster, max_kerzen, intraday in ZEITRAHMEN_LISTE:
            print(f"Teste {symbol} {zeitrahmen} ...", flush=True)
            try:
                zeilen = zeitrahmen_testen(symbol, zeitrahmen, minuten, fenster, max_kerzen, intraday)
                alle_zeilen.extend(zeilen)
                vergleiche.append(f"| {symbol} | {zeitrahmen} | {zeilen[0]['zeitraum']} | {zeilen[0]['kaufen_halten']:+.1f} % |")
            except Exception as fehler:
                fehler_liste.append(f"- {symbol} {zeitrahmen}: {fehler}")

    genug = [zeile for zeile in alle_zeilen if zeile["trades"] >= MINDEST_TRADES]
    beste = sorted(genug, key=lambda zeile: zeile["summe"], reverse=True)
    im_plus = sum(1 for zeile in genug if zeile["summe"] > 0)

    bericht = [
        "# Backtest-Bericht",
        f"Getestet: {len(alle_zeilen)} Varianten, davon {len(genug)} mit mind. {MINDEST_TRADES} Trades. "
        f"**{im_plus} davon im Plus** (nach Spread {bot.SPREAD_KOSTEN_PROZENT} % und "
        f"{UEBERNACHT_KOSTEN_PROZENT} % pro Nacht).",
        "",
        "Prozente = Summe der Kursbewegungen pro Trade, nicht dein Kontostand. "
        f"Testzeitraum: die letzten {TESTZEITRAUM_TAGE} Tage. Die KI kennt diese Daten beim Testen nicht.",
        "",
        "> **Achtung:** Bei so vielen Varianten sieht die beste oft nur durch Zufall gut aus. "
        "Eine Gewinner-Variante muss sich erst im Demokonto bestaetigen.",
        "",
        "## Top 15",
        tabelle_formatieren(beste[:15]),
        "",
        "## Zum Vergleich: einfach kaufen und halten",
        "| Markt | Zeitrahmen | Testzeitraum | Ergebnis |", "|---|---|---|---|", *vergleiche,
        "",
        "## Schlechteste 5",
        tabelle_formatieren(beste[-5:]),
    ]
    if fehler_liste:
        bericht += ["", "## Fehler", *fehler_liste]
    bericht += ["", "<details><summary>Alle Varianten</summary>", "",
                tabelle_formatieren(sorted(alle_zeilen, key=lambda zeile: zeile["summe"], reverse=True)),
                "", "</details>"]
    text = "\n".join(bericht)
    print(text)
    with open("backtest_bericht.md", "w") as datei:
        datei.write(text)
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a") as datei:
            datei.write(text)

    kurzfassung = f"{im_plus} von {len(genug)} Varianten im Plus."
    for zeile in beste[:3]:
        kurzfassung += (f"\n{zeile['markt']} {zeile['zeitrahmen']} {zeile['strategie']} "
                        f"{zeile['stop']}/{zeile['ziel']}: {zeile['summe']:+.1f} % ({zeile['trades']} Trades)")
    try:
        bot.push_senden("Backtest fertig", kurzfassung, "bar_chart")
    except Exception as fehler:
        print(f"Push fehlgeschlagen: {fehler}")


if __name__ == "__main__":
    main()
