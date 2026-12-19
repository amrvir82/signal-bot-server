"""
KI-Teil des Signal-Bots.
Das Modell lernt aus vergangenen 15-Minuten-Kerzen, ob ein Kauf zum aktuellen Zeitpunkt
eher das Gewinnziel oder den Stop-Loss erreicht (nach Kosten).
"""

import numpy as np
import pandas as pd
from sklearn.ensemble import HistGradientBoostingClassifier

HALTEDAUER_KERZEN = 16          # spaetestens nach 16 Kerzen (= 4 Stunden) wird verkauft
KI_SCHWELLE = 0.55              # Mindest-Wahrscheinlichkeit fuer einen Kauf


def merkmale_berechnen(tabelle):
    """Baut aus den Kerzen (+ Indikatoren aus signal_bot) die Eingaben fuer das Modell."""
    merkmale = pd.DataFrame(index=tabelle.index)
    schluss = tabelle["schluss"]
    for anzahl_kerzen in (1, 2, 4, 8, 16, 32):
        merkmale[f"rendite_{anzahl_kerzen}"] = schluss.pct_change(anzahl_kerzen) * 100
    merkmale["rsi"] = tabelle["rsi"]
    merkmale["ema_abstand"] = (tabelle["ema_kurz"] - tabelle["ema_lang"]) / tabelle["atr"]
    merkmale["kurs_zu_ema_lang"] = (schluss - tabelle["ema_lang"]) / tabelle["atr"]
    merkmale["atr_relativ"] = tabelle["atr"] / schluss * 100
    merkmale["atr_im_vergleich"] = tabelle["atr"] / tabelle["atr"].rolling(96).mean()
    merkmale["kerzen_spanne"] = (tabelle["hoch"] - tabelle["tief"]) / tabelle["atr"]
    hoch_8h = tabelle["hoch"].rolling(32).max()
    tief_8h = tabelle["tief"].rolling(32).min()
    merkmale["lage_im_bereich"] = (schluss - tief_8h) / (hoch_8h - tief_8h)
    merkmale["stunde"] = tabelle.index.hour + tabelle.index.minute / 60
    merkmale["wochentag"] = tabelle.index.weekday
    return merkmale.replace([np.inf, -np.inf], np.nan)


def handelsergebnisse_berechnen(tabelle, stop_in_atr, ziel_in_atr, handels_ende):
    """Fuer jede Kerze: Was waere passiert, wenn man zum Schlusskurs gekauft haette?
    Gibt (Ergebnis in % ohne Kosten, Index der Ausstiegskerze) zurueck. NaN = nicht auswertbar."""
    schluss = tabelle["schluss"].to_numpy()
    hoch = tabelle["hoch"].to_numpy()
    tief = tabelle["tief"].to_numpy()
    atr = tabelle["atr"].to_numpy()
    zeitpunkte = tabelle.index
    anzahl = len(tabelle)
    ergebnis = np.full(anzahl, np.nan)
    ausstieg_index = np.full(anzahl, -1)

    for einstieg_index in range(anzahl - HALTEDAUER_KERZEN - 1):
        einstieg = schluss[einstieg_index]
        stop_loss = einstieg - stop_in_atr * atr[einstieg_index]
        gewinnziel = einstieg + ziel_in_atr * atr[einstieg_index]
        ausstiegskurs, letzte_kerze = None, einstieg_index
        for kerze in range(einstieg_index + 1, einstieg_index + 1 + HALTEDAUER_KERZEN):
            # neuer Tag oder Handelsschluss -> zum Schlusskurs der letzten Kerze raus
            if (zeitpunkte[kerze].date() != zeitpunkte[einstieg_index].date()
                    or zeitpunkte[kerze].time() >= handels_ende):
                break
            letzte_kerze = kerze
            if tief[kerze] <= stop_loss:          # Stop-Loss zuerst pruefen (vorsichtig)
                ausstiegskurs = stop_loss
                break
            if hoch[kerze] >= gewinnziel:
                ausstiegskurs = gewinnziel
                break
        if letzte_kerze == einstieg_index:
            continue                               # keine Kerze mehr am selben Handelstag
        if ausstiegskurs is None:
            ausstiegskurs = schluss[letzte_kerze]
        ergebnis[einstieg_index] = (ausstiegskurs / einstieg - 1) * 100
        ausstieg_index[einstieg_index] = letzte_kerze
    return ergebnis, ausstieg_index


def modell_erstellen():
    return HistGradientBoostingClassifier(max_iter=200, learning_rate=0.05, max_depth=4,
                                          min_samples_leaf=50, l2_regularization=1.0,
                                          random_state=42)


def modell_trainieren(merkmale, ergebnis, kosten_prozent):
    gueltig = merkmale.notna().all(axis=1).to_numpy() & ~np.isnan(ergebnis)
    ziel = (ergebnis[gueltig] > kosten_prozent).astype(int)
    modell = modell_erstellen()
    modell.fit(merkmale[gueltig], ziel)
    return modell


def kauf_wahrscheinlichkeit(modell, merkmals_zeile):
    if merkmals_zeile.isna().any():
        return 0.0
    return float(modell.predict_proba(merkmals_zeile.to_frame().T)[0, 1])
