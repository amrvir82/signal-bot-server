"""
Ehrlicher Test der KI (Walk-Forward):
Das Modell wird immer nur mit AELTEREN Daten trainiert und mit NEUEREN getestet, die es nie gesehen hat.
Verglichen werden: KI, der bisherige Regel-Bot und "bei jeder Gelegenheit kaufen".
Ergebnis landet in ki_bericht.md (und in der GitHub-Zusammenfassung).

Aufruf: python ki_training.py
"""

import os

import numpy as np

import ki
import signal_bot as bot

ANZAHL_TESTABSCHNITTE = 5
SCHWELLEN = [0.50, 0.55, 0.60, 0.65]


def trades_auswaehlen(kandidaten, ergebnis, ausstieg_index):
    """Waehlt Trades nacheinander aus - erst nach dem Ausstieg darf neu gekauft werden."""
    gewaehlte_ergebnisse, frei_ab = [], -1
    for index in np.where(kandidaten)[0]:
        if index <= frei_ab or np.isnan(ergebnis[index]):
            continue
        gewaehlte_ergebnisse.append(ergebnis[index] - bot.SPREAD_KOSTEN_PROZENT)
        frei_ab = ausstieg_index[index]
    return np.array(gewaehlte_ergebnisse)


def kennzahlen(ergebnisse):
    if len(ergebnisse) == 0:
        return {"trades": 0, "treffer": 0.0, "summe": 0.0, "schnitt": 0.0, "max_rueckgang": 0.0}
    verlauf = np.cumsum(ergebnisse)
    max_rueckgang = float(np.max(np.maximum.accumulate(np.concatenate([[0], verlauf]))[1:] - verlauf))
    return {"trades": len(ergebnisse), "treffer": float(np.mean(ergebnisse > 0) * 100),
            "summe": float(verlauf[-1]), "schnitt": float(np.mean(ergebnisse)),
            "max_rueckgang": max_rueckgang}


def symbol_auswerten(symbol):
    tabelle = bot.indikatoren_berechnen(bot.kerzen_laden(symbol, anzahl_fenster=12))
    merkmale = ki.merkmale_berechnen(tabelle)
    ergebnis, ausstieg_index = ki.handelsergebnisse_berechnen(
        tabelle, bot.STOP_LOSS_IN_ATR, bot.GEWINNZIEL_IN_ATR, bot.HANDELS_ENDE)

    einstieg_erlaubt = np.array([bot.ist_einstiegszeit(zeitpunkt) for zeitpunkt in tabelle.index])
    regel_signal = tabelle["kreuzt_hoch"].to_numpy() & (tabelle["rsi"].to_numpy() < bot.RSI_UEBERKAUFT)
    gueltig = merkmale.notna().all(axis=1).to_numpy() & ~np.isnan(ergebnis)

    gueltige_positionen = np.where(gueltig)[0]
    abschnitte = np.array_split(gueltige_positionen, ANZAHL_TESTABSCHNITTE + 1)

    gesammelt = {"Regel-Bot": [], "Immer kaufen": [], **{f"KI ab {s:.0%}": [] for s in SCHWELLEN}}
    for nummer in range(1, ANZAHL_TESTABSCHNITTE + 1):
        trainings_positionen = np.concatenate(abschnitte[:nummer])[:-ki.HALTEDAUER_KERZEN]  # Luecke gegen Datenleck
        test_positionen = abschnitte[nummer]
        if len(trainings_positionen) < 500 or len(test_positionen) == 0:
            continue
        trainings_maske = np.zeros(len(tabelle), bool)
        trainings_maske[trainings_positionen] = True
        modell = ki.modell_trainieren(merkmale[trainings_maske], ergebnis[trainings_maske],
                                      bot.SPREAD_KOSTEN_PROZENT)

        test_maske = np.zeros(len(tabelle), bool)
        test_maske[test_positionen] = True
        wahrscheinlichkeit = np.zeros(len(tabelle))
        wahrscheinlichkeit[test_positionen] = modell.predict_proba(merkmale.iloc[test_positionen])[:, 1]

        basis = test_maske & einstieg_erlaubt
        gesammelt["Regel-Bot"].extend(trades_auswaehlen(basis & regel_signal, ergebnis, ausstieg_index))
        gesammelt["Immer kaufen"].extend(trades_auswaehlen(basis, ergebnis, ausstieg_index))
        for schwelle in SCHWELLEN:
            gesammelt[f"KI ab {schwelle:.0%}"].extend(
                trades_auswaehlen(basis & (wahrscheinlichkeit >= schwelle), ergebnis, ausstieg_index))

    test_beginn = tabelle.index[abschnitte[1][0]].strftime("%d.%m.%Y")
    test_ende = tabelle.index[abschnitte[-1][-1]].strftime("%d.%m.%Y")
    zeilen = [f"## {symbol}",
              f"Daten: {tabelle.index[0]:%d.%m.%Y} bis {tabelle.index[-1]:%d.%m.%Y}, "
              f"getestet (ungesehen): {test_beginn} bis {test_ende}", "",
              "| Strategie | Trades | Gewinner | Summe | pro Trade | groesster Rueckgang |",
              "|---|---|---|---|---|---|"]
    for name, ergebnisse in gesammelt.items():
        werte = kennzahlen(np.array(ergebnisse))
        zeilen.append(f"| {name} | {werte['trades']} | {werte['treffer']:.0f} % | {werte['summe']:+.2f} % | "
                      f"{werte['schnitt']:+.3f} % | {werte['max_rueckgang']:.2f} % |")
    return "\n".join(zeilen)


def main():
    teile = ["# KI-Test (Walk-Forward)",
             f"Stop-Loss {bot.STOP_LOSS_IN_ATR} ATR, Ziel {bot.GEWINNZIEL_IN_ATR} ATR, "
             f"max. {ki.HALTEDAUER_KERZEN} Kerzen, Kosten {bot.SPREAD_KOSTEN_PROZENT} % pro Trade. "
             "Prozente beziehen sich auf den Kurs, nicht auf dein Konto.", ""]
    for symbol in bot.SYMBOLE:
        try:
            teile.append(symbol_auswerten(symbol))
        except Exception as fehler:
            teile.append(f"## {symbol}\nFehler: {fehler}")
        teile.append("")
    teile.append("**So lesen:** Die KI ist nur dann besser, wenn sie bei *Summe* und *pro Trade* klar vor "
                 "'Regel-Bot' und 'Immer kaufen' liegt - und das bei genug Trades (mind. 50).")
    bericht = "\n".join(teile)
    print(bericht)
    with open("ki_bericht.md", "w") as datei:
        datei.write(bericht)
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a") as datei:
            datei.write(bericht)


if __name__ == "__main__":
    main()
