"""Wochenbericht: wertet protokoll.csv der letzten 7 Tage aus und schickt das Ergebnis per Push.
Zusaetzlich wird der Kontostand vom (Demo-)Konto geholt und mit dem Stand der Vorwoche verglichen."""
import csv
import datetime
import json

import signal_bot as bot

STAND_DATEI = bot.ORDNER / "wochenbericht_stand.json"


def trades_der_woche():
    if not bot.PROTOKOLL_DATEI.exists():
        return []
    grenze = datetime.datetime.now(bot.ZEITZONE).replace(tzinfo=None) - datetime.timedelta(days=7)
    with open(bot.PROTOKOLL_DATEI, newline="") as datei:
        zeilen = list(csv.DictReader(datei, delimiter=";"))
    trades = []
    for zeile in zeilen:
        try:
            datum = datetime.datetime.strptime(zeile["datum"], "%Y-%m-%d %H:%M")
            if datum >= grenze:
                zeile["ergebnis"] = float(zeile["ergebnis_prozent"])
                trades.append(zeile)
        except (KeyError, ValueError):
            continue
    return trades


def kontostand_holen():
    """Gibt (Kontostand, Waehrung) des bevorzugten Kontos zurueck oder (None, '') bei einem Fehler."""
    try:
        bot.capital_einloggen()
        _, antwort = bot.capital_anfrage("/api/v1/accounts")
        konten = antwort.get("accounts", [])
        konto = next((eintrag for eintrag in konten if eintrag.get("preferred")), konten[0] if konten else None)
        if not konto:
            return None, ""
        return float(konto["balance"]["balance"]), konto.get("currency", "EUR")
    except Exception as fehler:  # Bericht soll auch ohne Kontostand rausgehen
        print(f"Kontostand nicht abrufbar: {fehler}", flush=True)
        return None, ""


def bericht_erstellen():
    trades = trades_der_woche()
    zeilen = []
    if trades:
        gewinner = [trade for trade in trades if trade["ergebnis"] > 0]
        summe = sum(trade["ergebnis"] for trade in trades)
        bester = max(trades, key=lambda trade: trade["ergebnis"])
        schlechtester = min(trades, key=lambda trade: trade["ergebnis"])
        anzahl_long = sum(1 for trade in trades if trade.get("richtung") == "long")
        zeilen.append(f"{len(trades)} Trades ({anzahl_long} Kauf, {len(trades) - anzahl_long} Short)")
        zeilen.append(f"Treffer: {len(gewinner)} von {len(trades)} ({len(gewinner) / len(trades):.0%})")
        zeilen.append(f"Summe: {summe:+.2f} % vom Kurs")
        zeilen.append(f"Bester: {bester['ergebnis']:+.2f} %, schlechtester: {schlechtester['ergebnis']:+.2f} %")
    else:
        zeilen.append("Diese Woche keine Trades.")

    kontostand, waehrung = kontostand_holen()
    if kontostand is not None:
        vorher = None
        if STAND_DATEI.exists():
            vorher = json.loads(STAND_DATEI.read_text()).get("kontostand")
        zeile = f"Demokonto: {kontostand:,.2f} {waehrung}".replace(",", "X").replace(".", ",").replace("X", ".")
        if vorher is not None:
            differenz = kontostand - vorher
            zeile += f" ({differenz:+,.2f} {waehrung} zur Vorwoche)".replace(",", "X").replace(".", ",").replace("X", ".")
        zeilen.append(zeile)
        STAND_DATEI.write_text(json.dumps({"kontostand": kontostand,
                                           "datum": datetime.date.today().isoformat()}))
    return "\n".join(zeilen)


if __name__ == "__main__":
    text = bericht_erstellen()
    print(text)
    bot.push_senden("Wochenbericht", text, "bar_chart")
