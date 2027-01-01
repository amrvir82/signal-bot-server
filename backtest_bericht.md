# Backtest-Bericht
Getestet: 768 Varianten, davon 496 mit mind. 30 Trades. **123 davon im Plus** (nach Spread 0.03 % und 0.02 % pro Nacht).

Prozente = Summe der Kursbewegungen pro Trade, nicht dein Kontostand. Testzeitraum: die letzten 90 Tage. Die KI kennt diese Daten beim Testen nicht.

> **Achtung:** Bei so vielen Varianten sieht die beste oft nur durch Zufall gut aus. Eine Gewinner-Variante muss sich erst im Demokonto bestaetigen.

## Ueberblick pro Markt
| Markt | Varianten im Plus | beste Variante | Ergebnis |
|---|---|---|---|
| GOLD | 12 von 63 | HOUR KI long+short 60% 2.0/4.0 | +6.1 % (70 Trades) |
| SILVER | 11 von 61 | HOUR Regel long+short 1.0/3.0 | +9.2 % (54 Trades) |
| US500 | 11 von 61 | HOUR_4 KI long+short 60% 1.5/2.0 | +14.6 % (35 Trades) |
| US100 | 17 von 67 | HOUR Regel short 1.5/4.5 | +13.7 % (33 Trades) |
| DE40 | 23 von 56 | HOUR Regel long+short 1.5/2.0 | +9.1 % (38 Trades) |
| OIL_CRUDE | 20 von 67 | HOUR_4 KI long 60% 1.5/2.0 | +14.5 % (31 Trades) |
| EURUSD | 7 von 61 | HOUR KI long+short 55% 1.0/3.0 | +3.3 % (64 Trades) |
| BTCUSD | 22 von 60 | HOUR_4 KI long+short 60% 1.5/2.0 | +33.4 % (32 Trades) |

## Top 15
| Markt | Zeitrahmen | Strategie | Stop/Ziel | Trades | Gewinner | Summe | pro Trade | Profitfaktor | groesster Rueckgang |
|---|---|---|---|---|---|---|---|---|---|
| BTCUSD | HOUR_4 | KI long+short 60% | 1.5/2.0 | 32 | 53 % | +33.4 % | +1.044 % | 2.02 | 8.1 % |
| BTCUSD | HOUR | KI long+short 55% | 2.0/4.0 | 85 | 46 % | +24.9 % | +0.293 % | 1.35 | 10.3 % |
| BTCUSD | HOUR_4 | KI long+short 55% | 1.5/2.0 | 38 | 47 % | +16.2 % | +0.426 % | 1.33 | 15.0 % |
| BTCUSD | HOUR | KI long+short 60% | 1.5/2.0 | 97 | 47 % | +15.6 % | +0.161 % | 1.25 | 9.5 % |
| BTCUSD | HOUR | KI long+short 60% | 1.5/4.5 | 34 | 44 % | +14.9 % | +0.439 % | 1.62 | 8.9 % |
| US500 | HOUR_4 | KI long+short 60% | 1.5/2.0 | 35 | 66 % | +14.6 % | +0.417 % | 2.22 | 2.7 % |
| OIL_CRUDE | HOUR_4 | KI long 60% | 1.5/2.0 | 31 | 52 % | +14.5 % | +0.467 % | 1.45 | 7.4 % |
| BTCUSD | MINUTE_15 | Regel short | 2.0/4.0 | 63 | 56 % | +13.7 % | +0.218 % | 1.84 | 2.9 % |
| US100 | HOUR | Regel short | 1.5/4.5 | 33 | 48 % | +13.7 % | +0.415 % | 2.14 | 3.6 % |
| US500 | HOUR_4 | KI long+short 55% | 1.5/2.0 | 38 | 63 % | +13.1 % | +0.344 % | 1.91 | 3.1 % |
| BTCUSD | HOUR | KI long+short 55% | 1.5/4.5 | 50 | 40 % | +12.1 % | +0.243 % | 1.29 | 8.1 % |
| BTCUSD | HOUR | KI long+short 55% | 1.0/3.0 | 43 | 35 % | +11.0 % | +0.257 % | 1.40 | 7.5 % |
| BTCUSD | HOUR | Regel long+short | 2.0/4.0 | 36 | 47 % | +10.7 % | +0.298 % | 1.42 | 9.2 % |
| BTCUSD | MINUTE_15 | Regel short | 1.5/4.5 | 68 | 47 % | +9.6 % | +0.142 % | 1.51 | 4.2 % |
| BTCUSD | MINUTE_15 | Regel short | 1.5/2.0 | 68 | 56 % | +9.3 % | +0.137 % | 1.54 | 3.8 % |

## Zum Vergleich: einfach kaufen und halten
| Markt | Zeitrahmen | Testzeitraum | Ergebnis |
|---|---|---|---|
| GOLD | MINUTE_15 | 05.10.26-31.12.26 | -13.6 % |
| GOLD | HOUR | 05.10.26-31.12.26 | -13.7 % |
| GOLD | HOUR_4 | 02.10.26-31.12.26 | -13.6 % |
| SILVER | MINUTE_15 | 05.10.26-31.12.26 | -30.5 % |
| SILVER | HOUR | 05.10.26-31.12.26 | -30.5 % |
| SILVER | HOUR_4 | 02.10.26-31.12.26 | -30.0 % |
| US500 | MINUTE_15 | 05.10.26-31.12.26 | -6.2 % |
| US500 | HOUR | 05.10.26-31.12.26 | -6.3 % |
| US500 | HOUR_4 | 02.10.26-31.12.26 | -6.1 % |
| US100 | MINUTE_15 | 05.10.26-31.12.26 | -11.8 % |
| US100 | HOUR | 05.10.26-31.12.26 | -11.9 % |
| US100 | HOUR_4 | 02.10.26-31.12.26 | -11.6 % |
| DE40 | MINUTE_15 | 05.10.26-31.12.26 | +4.3 % |
| DE40 | HOUR | 05.10.26-31.12.26 | +4.2 % |
| DE40 | HOUR_4 | 02.10.26-31.12.26 | +4.4 % |
| OIL_CRUDE | MINUTE_15 | 05.10.26-31.12.26 | -11.1 % |
| OIL_CRUDE | HOUR | 05.10.26-31.12.26 | -10.7 % |
| OIL_CRUDE | HOUR_4 | 02.10.26-31.12.26 | -10.9 % |
| EURUSD | MINUTE_15 | 04.10.26-31.12.26 | -6.4 % |
| EURUSD | HOUR | 04.10.26-31.12.26 | -6.3 % |
| EURUSD | HOUR_4 | 02.10.26-31.12.26 | -6.3 % |
| BTCUSD | MINUTE_15 | 03.10.26-01.01.27 | -41.7 % |
| BTCUSD | HOUR | 03.10.26-01.01.27 | -41.8 % |
| BTCUSD | HOUR_4 | 03.10.26-01.01.27 | -41.8 % |

## Schlechteste 5
| Markt | Zeitrahmen | Strategie | Stop/Ziel | Trades | Gewinner | Summe | pro Trade | Profitfaktor | groesster Rueckgang |
|---|---|---|---|---|---|---|---|---|---|
| BTCUSD | MINUTE_15 | Immer kaufen | 1.5/4.5 | 354 | 31 % | -49.9 % | -0.141 % | 0.65 | 57.8 % |
| BTCUSD | MINUTE_15 | Immer kaufen | 1.0/3.0 | 478 | 26 % | -52.8 % | -0.110 % | 0.65 | 59.0 % |
| BTCUSD | HOUR | Immer kaufen | 1.5/2.0 | 190 | 35 % | -56.1 % | -0.295 % | 0.65 | 67.9 % |
| BTCUSD | HOUR | Immer kaufen | 1.5/4.5 | 140 | 24 % | -56.4 % | -0.403 % | 0.57 | 65.0 % |
| BTCUSD | HOUR | Immer kaufen | 2.0/4.0 | 122 | 30 % | -57.6 % | -0.472 % | 0.56 | 67.0 % |

<details><summary>Alle Varianten</summary>

| Markt | Zeitrahmen | Strategie | Stop/Ziel | Trades | Gewinner | Summe | pro Trade | Profitfaktor | groesster Rueckgang |
|---|---|---|---|---|---|---|---|---|---|
| BTCUSD | HOUR_4 | KI long+short 55% | 1.5/4.5 | 17 | 59 % | +48.9 % | +2.877 % | 4.11 | 6.6 % |
| BTCUSD | HOUR_4 | KI long+short 60% | 2.0/4.0 | 19 | 53 % | +34.3 % | +1.803 % | 2.78 | 8.1 % |
| BTCUSD | HOUR_4 | KI long+short 60% | 1.5/2.0 | 32 | 53 % | +33.4 % | +1.044 % | 2.02 | 8.1 % |
| BTCUSD | HOUR_4 | KI long+short 60% | 1.5/4.5 | 12 | 58 % | +32.3 % | +2.691 % | 3.16 | 8.2 % |
| BTCUSD | HOUR_4 | KI long+short 55% | 2.0/4.0 | 24 | 50 % | +31.6 % | +1.318 % | 2.06 | 8.4 % |
| BTCUSD | HOUR | KI long+short 55% | 2.0/4.0 | 85 | 46 % | +24.9 % | +0.293 % | 1.35 | 10.3 % |
| BTCUSD | HOUR_4 | KI long+short 60% | 1.0/3.0 | 12 | 50 % | +20.5 % | +1.704 % | 2.46 | 5.6 % |
| BTCUSD | HOUR | Regel short | 2.0/4.0 | 27 | 56 % | +19.9 % | +0.736 % | 2.37 | 4.5 % |
| BTCUSD | HOUR | KI long+short 60% | 1.0/3.0 | 23 | 52 % | +19.6 % | +0.850 % | 2.68 | 3.3 % |
| BTCUSD | HOUR_4 | KI long+short 55% | 1.5/2.0 | 38 | 47 % | +16.2 % | +0.426 % | 1.33 | 15.0 % |
| OIL_CRUDE | HOUR_4 | Regel long+short | 2.0/4.0 | 8 | 75 % | +16.2 % | +2.023 % | 3.49 | 3.6 % |
| BTCUSD | HOUR_4 | Regel short | 1.5/2.0 | 13 | 69 % | +16.1 % | +1.238 % | 2.87 | 5.6 % |
| BTCUSD | HOUR | KI long+short 60% | 1.5/2.0 | 97 | 47 % | +15.6 % | +0.161 % | 1.25 | 9.5 % |
| BTCUSD | HOUR_4 | KI long+short 55% | 1.0/3.0 | 16 | 50 % | +15.6 % | +0.974 % | 1.65 | 18.9 % |
| OIL_CRUDE | HOUR_4 | Regel long+short | 1.5/4.5 | 8 | 62 % | +15.5 % | +1.937 % | 3.12 | 4.6 % |
| SILVER | HOUR_4 | Regel short | 1.0/3.0 | 10 | 60 % | +15.2 % | +1.521 % | 3.37 | 3.1 % |
| SILVER | HOUR_4 | Regel short | 1.5/4.5 | 9 | 67 % | +15.1 % | +1.682 % | 3.18 | 4.6 % |
| BTCUSD | HOUR | KI long+short 60% | 1.5/4.5 | 34 | 44 % | +14.9 % | +0.439 % | 1.62 | 8.9 % |
| US500 | HOUR_4 | KI long+short 60% | 1.5/2.0 | 35 | 66 % | +14.6 % | +0.417 % | 2.22 | 2.7 % |
| US500 | HOUR_4 | KI long+short 55% | 2.0/4.0 | 18 | 61 % | +14.6 % | +0.810 % | 2.53 | 3.2 % |
| OIL_CRUDE | HOUR_4 | KI long 60% | 1.5/2.0 | 31 | 52 % | +14.5 % | +0.467 % | 1.45 | 7.4 % |
| US100 | HOUR_4 | Regel short | 2.0/4.0 | 5 | 80 % | +13.8 % | +2.761 % | 14.42 | 1.0 % |
| BTCUSD | MINUTE_15 | Regel short | 2.0/4.0 | 63 | 56 % | +13.7 % | +0.218 % | 1.84 | 2.9 % |
| US100 | HOUR | Regel short | 1.5/4.5 | 33 | 48 % | +13.7 % | +0.415 % | 2.14 | 3.6 % |
| OIL_CRUDE | HOUR_4 | Regel short | 1.5/4.5 | 6 | 67 % | +13.3 % | +2.221 % | 3.99 | 2.2 % |
| US500 | HOUR_4 | KI long+short 55% | 1.5/2.0 | 38 | 63 % | +13.1 % | +0.344 % | 1.91 | 3.1 % |
| OIL_CRUDE | HOUR_4 | KI long+short 55% | 2.0/4.0 | 23 | 43 % | +12.5 % | +0.546 % | 1.35 | 12.5 % |
| OIL_CRUDE | HOUR_4 | KI long+short 60% | 2.0/4.0 | 22 | 45 % | +12.5 % | +0.570 % | 1.37 | 11.3 % |
| BTCUSD | HOUR | KI long+short 55% | 1.5/4.5 | 50 | 40 % | +12.1 % | +0.243 % | 1.29 | 8.1 % |
| US500 | HOUR_4 | KI long 60% | 2.0/4.0 | 12 | 58 % | +11.8 % | +0.987 % | 2.89 | 3.1 % |
| BTCUSD | HOUR_4 | Regel short | 1.5/4.5 | 13 | 54 % | +11.6 % | +0.896 % | 2.00 | 5.6 % |
| SILVER | HOUR | Regel short | 1.5/2.0 | 29 | 62 % | +11.3 % | +0.391 % | 1.81 | 3.3 % |
| SILVER | HOUR_4 | Regel short | 1.5/2.0 | 9 | 67 % | +11.3 % | +1.257 % | 2.63 | 4.6 % |
| US100 | HOUR_4 | Regel short | 1.0/3.0 | 5 | 80 % | +11.1 % | +2.223 % | 18.52 | 0.6 % |
| US500 | HOUR_4 | KI long 55% | 2.0/4.0 | 15 | 53 % | +11.1 % | +0.741 % | 2.30 | 4.5 % |
| US100 | HOUR_4 | KI long+short 55% | 1.0/3.0 | 19 | 37 % | +11.1 % | +0.584 % | 1.72 | 6.5 % |
| BTCUSD | HOUR | KI long+short 55% | 1.0/3.0 | 43 | 35 % | +11.0 % | +0.257 % | 1.40 | 7.5 % |
| SILVER | HOUR_4 | Regel short | 2.0/4.0 | 9 | 67 % | +11.0 % | +1.222 % | 2.19 | 6.1 % |
| US500 | HOUR_4 | KI long+short 60% | 2.0/4.0 | 16 | 56 % | +10.9 % | +0.680 % | 2.17 | 3.0 % |
| SILVER | HOUR | Regel short | 1.0/3.0 | 29 | 41 % | +10.7 % | +0.371 % | 1.76 | 3.4 % |
| BTCUSD | HOUR | Regel long+short | 2.0/4.0 | 36 | 47 % | +10.7 % | +0.298 % | 1.42 | 9.2 % |
| OIL_CRUDE | HOUR_4 | Regel short | 2.0/4.0 | 6 | 67 % | +10.6 % | +1.767 % | 2.80 | 3.0 % |
| US500 | HOUR_4 | KI long+short 55% | 1.5/4.5 | 18 | 44 % | +10.3 % | +0.574 % | 1.93 | 2.6 % |
| US100 | HOUR_4 | Regel short | 1.5/4.5 | 5 | 60 % | +9.8 % | +1.960 % | 6.01 | 2.0 % |
| BTCUSD | MINUTE_15 | Regel short | 1.5/4.5 | 68 | 47 % | +9.6 % | +0.142 % | 1.51 | 4.2 % |
| OIL_CRUDE | HOUR_4 | KI long 55% | 1.5/4.5 | 16 | 38 % | +9.4 % | +0.588 % | 1.45 | 9.9 % |
| BTCUSD | MINUTE_15 | Regel short | 1.5/2.0 | 68 | 56 % | +9.3 % | +0.137 % | 1.54 | 3.8 % |
| SILVER | HOUR | Regel long+short | 1.0/3.0 | 54 | 33 % | +9.2 % | +0.170 % | 1.30 | 7.1 % |
| US100 | HOUR | Regel long+short | 1.5/4.5 | 49 | 39 % | +9.1 % | +0.186 % | 1.42 | 5.7 % |
| DE40 | HOUR | Regel long+short | 1.5/2.0 | 38 | 71 % | +9.1 % | +0.240 % | 2.98 | 1.0 % |
| BTCUSD | HOUR | Regel short | 1.5/4.5 | 30 | 40 % | +9.0 % | +0.299 % | 1.46 | 6.7 % |
| US100 | HOUR_4 | Regel long+short | 2.0/4.0 | 7 | 57 % | +9.0 % | +1.280 % | 2.68 | 5.3 % |
| US100 | HOUR | Regel short | 1.0/3.0 | 34 | 41 % | +9.0 % | +0.263 % | 1.92 | 3.7 % |
| US100 | HOUR_4 | Regel long+short | 1.5/4.5 | 8 | 50 % | +8.9 % | +1.117 % | 2.60 | 3.3 % |
| BTCUSD | HOUR | Regel long+short | 1.5/4.5 | 44 | 39 % | +8.8 % | +0.201 % | 1.31 | 6.7 % |
| US100 | MINUTE_15 | Regel short | 1.5/4.5 | 57 | 42 % | +8.5 % | +0.149 % | 1.86 | 2.1 % |
| BTCUSD | HOUR_4 | Regel short | 2.0/4.0 | 13 | 54 % | +8.4 % | +0.650 % | 1.63 | 7.4 % |
| US100 | HOUR_4 | KI long 55% | 1.0/3.0 | 12 | 33 % | +8.3 % | +0.692 % | 1.77 | 6.5 % |
| US100 | HOUR | Regel short | 2.0/4.0 | 32 | 50 % | +8.3 % | +0.259 % | 1.56 | 4.6 % |
| DE40 | HOUR_4 | Regel long | 2.0/4.0 | 8 | 75 % | +8.3 % | +1.035 % | 4.48 | 1.2 % |
| DE40 | HOUR | Regel long+short | 1.5/4.5 | 35 | 51 % | +8.2 % | +0.233 % | 2.17 | 2.0 % |
| US100 | HOUR_4 | Regel short | 1.5/2.0 | 6 | 83 % | +8.1 % | +1.351 % | 9.75 | 0.9 % |
| US500 | HOUR_4 | Regel long+short | 1.0/3.0 | 11 | 55 % | +7.8 % | +0.713 % | 3.65 | 1.6 % |
| OIL_CRUDE | HOUR_4 | Regel short | 1.0/3.0 | 6 | 50 % | +7.7 % | +1.275 % | 2.80 | 1.5 % |
| US500 | HOUR_4 | KI long 60% | 1.5/4.5 | 11 | 45 % | +7.5 % | +0.677 % | 2.12 | 3.4 % |
| BTCUSD | HOUR_4 | KI long 60% | 2.0/4.0 | 10 | 50 % | +7.4 % | +0.738 % | 1.44 | 15.4 % |
| US500 | HOUR_4 | Regel short | 1.5/2.0 | 7 | 100 % | +7.3 % | +1.049 % | 99.00 | 0.0 % |
| US500 | HOUR_4 | KI long 55% | 1.5/4.5 | 11 | 45 % | +7.3 % | +0.660 % | 2.08 | 3.5 % |
| GOLD | HOUR_4 | Regel short | 1.5/4.5 | 6 | 67 % | +7.2 % | +1.206 % | 3.85 | 1.6 % |
| SILVER | MINUTE_15 | KI long+short 55% | 1.5/2.0 | 253 | 50 % | +7.1 % | +0.028 % | 1.09 | 12.0 % |
| US500 | HOUR_4 | Regel long+short | 1.5/4.5 | 8 | 50 % | +6.9 % | +0.867 % | 3.01 | 2.5 % |
| US100 | HOUR | Regel short | 1.5/2.0 | 33 | 61 % | +6.9 % | +0.209 % | 1.68 | 4.0 % |
| US500 | HOUR_4 | KI long 60% | 1.5/2.0 | 22 | 59 % | +6.8 % | +0.310 % | 1.78 | 2.7 % |
| US500 | HOUR | Regel long+short | 1.5/4.5 | 39 | 38 % | +6.8 % | +0.174 % | 1.67 | 3.0 % |
| BTCUSD | HOUR | Regel long+short | 1.5/2.0 | 46 | 48 % | +6.7 % | +0.145 % | 1.25 | 8.1 % |
| OIL_CRUDE | HOUR_4 | KI long+short 60% | 1.5/2.0 | 35 | 46 % | +6.6 % | +0.189 % | 1.16 | 8.1 % |
| US100 | MINUTE_15 | Regel short | 2.0/4.0 | 54 | 46 % | +6.6 % | +0.123 % | 1.62 | 2.9 % |
| US500 | HOUR_4 | KI long 55% | 1.5/2.0 | 24 | 54 % | +6.6 % | +0.274 % | 1.65 | 3.2 % |
| SILVER | HOUR_4 | Regel long+short | 1.5/4.5 | 11 | 55 % | +6.5 % | +0.593 % | 1.61 | 4.3 % |
| US500 | HOUR_4 | KI long+short 60% | 1.5/4.5 | 15 | 40 % | +6.5 % | +0.433 % | 1.63 | 3.7 % |
| GOLD | HOUR_4 | Regel short | 1.0/3.0 | 7 | 71 % | +6.4 % | +0.911 % | 4.36 | 1.3 % |
| OIL_CRUDE | HOUR_4 | Regel short | 1.5/2.0 | 6 | 67 % | +6.3 % | +1.057 % | 2.42 | 2.2 % |
| DE40 | HOUR | Regel long+short | 2.0/4.0 | 29 | 52 % | +6.2 % | +0.215 % | 1.87 | 1.9 % |
| US100 | HOUR_4 | KI long+short 60% | 1.0/3.0 | 13 | 31 % | +6.2 % | +0.480 % | 1.53 | 7.9 % |
| BTCUSD | HOUR | KI long+short 60% | 2.0/4.0 | 69 | 45 % | +6.2 % | +0.090 % | 1.10 | 13.0 % |
| SILVER | HOUR | Regel long+short | 1.5/2.0 | 48 | 48 % | +6.1 % | +0.128 % | 1.20 | 7.5 % |
| GOLD | HOUR | KI long+short 60% | 2.0/4.0 | 70 | 49 % | +6.1 % | +0.087 % | 1.19 | 8.2 % |
| US500 | HOUR | Regel short | 2.0/4.0 | 24 | 54 % | +5.9 % | +0.247 % | 2.00 | 3.2 % |
| DE40 | HOUR_4 | KI long 55% | 1.5/4.5 | 10 | 50 % | +5.9 % | +0.593 % | 2.32 | 3.0 % |
| SILVER | HOUR_4 | Regel long+short | 1.5/2.0 | 12 | 50 % | +5.9 % | +0.490 % | 1.46 | 4.3 % |
| OIL_CRUDE | MINUTE_15 | KI long 60% | 1.5/2.0 | 138 | 51 % | +5.9 % | +0.042 % | 1.14 | 8.0 % |
| OIL_CRUDE | HOUR_4 | Regel long+short | 1.5/2.0 | 8 | 62 % | +5.8 % | +0.725 % | 1.79 | 4.6 % |
| OIL_CRUDE | MINUTE_15 | KI long 55% | 1.5/2.0 | 231 | 48 % | +5.8 % | +0.025 % | 1.08 | 13.5 % |
| DE40 | HOUR_4 | Regel long+short | 2.0/4.0 | 12 | 58 % | +5.7 % | +0.477 % | 1.88 | 3.4 % |
| BTCUSD | HOUR_4 | KI long 60% | 1.0/3.0 | 6 | 33 % | +5.6 % | +0.929 % | 1.75 | 5.6 % |
| GOLD | HOUR_4 | Regel short | 1.5/2.0 | 7 | 86 % | +5.4 % | +0.778 % | 4.33 | 1.6 % |
| GOLD | HOUR_4 | Regel short | 2.0/4.0 | 6 | 67 % | +5.4 % | +0.896 % | 2.60 | 2.2 % |
| US500 | HOUR_4 | Regel short | 1.5/4.5 | 6 | 50 % | +5.4 % | +0.894 % | 3.25 | 1.5 % |
| SILVER | MINUTE_15 | KI long+short 60% | 1.5/2.0 | 177 | 50 % | +5.3 % | +0.030 % | 1.10 | 13.6 % |
| US500 | HOUR_4 | KI long 55% | 1.0/3.0 | 10 | 50 % | +5.2 % | +0.520 % | 2.42 | 1.7 % |
| DE40 | MINUTE_15 | Regel long | 2.0/4.0 | 56 | 55 % | +5.2 % | +0.093 % | 1.95 | 1.2 % |
| US500 | HOUR_4 | Regel short | 2.0/4.0 | 6 | 67 % | +5.2 % | +0.862 % | 2.78 | 1.9 % |
| DE40 | MINUTE_15 | Regel long | 1.5/4.5 | 56 | 52 % | +5.1 % | +0.091 % | 1.99 | 1.0 % |
| US500 | HOUR_4 | KI long 60% | 1.0/3.0 | 6 | 67 % | +5.1 % | +0.848 % | 3.48 | 1.1 % |
| DE40 | HOUR_4 | Regel long | 1.0/3.0 | 9 | 56 % | +5.1 % | +0.561 % | 3.16 | 2.3 % |
| US500 | HOUR | Regel short | 1.5/4.5 | 25 | 40 % | +5.0 % | +0.200 % | 1.86 | 2.5 % |
| DE40 | HOUR_4 | KI long 55% | 2.0/4.0 | 12 | 50 % | +5.0 % | +0.416 % | 1.71 | 2.4 % |
| SILVER | HOUR | Regel short | 1.5/4.5 | 28 | 36 % | +4.9 % | +0.176 % | 1.22 | 10.1 % |
| DE40 | HOUR | KI long 55% | 1.5/4.5 | 33 | 39 % | +4.8 % | +0.144 % | 1.46 | 2.4 % |
| DE40 | HOUR | Regel long | 2.0/4.0 | 20 | 55 % | +4.6 % | +0.231 % | 1.98 | 2.1 % |
| OIL_CRUDE | HOUR | Regel long | 1.5/2.0 | 32 | 50 % | +4.6 % | +0.143 % | 1.25 | 6.6 % |
| DE40 | HOUR_4 | Immer kaufen | 1.5/4.5 | 33 | 33 % | +4.5 % | +0.138 % | 1.22 | 6.4 % |
| BTCUSD | HOUR | Regel short | 1.0/3.0 | 32 | 31 % | +4.5 % | +0.141 % | 1.27 | 4.5 % |
| DE40 | HOUR | Regel long | 1.5/4.5 | 20 | 55 % | +4.5 % | +0.224 % | 2.17 | 1.7 % |
| US500 | HOUR_4 | Regel long+short | 1.5/2.0 | 10 | 70 % | +4.5 % | +0.447 % | 2.41 | 2.5 % |
| US500 | HOUR | Regel long+short | 2.0/4.0 | 35 | 43 % | +4.4 % | +0.127 % | 1.40 | 3.9 % |
| DE40 | HOUR_4 | Regel long | 1.5/2.0 | 9 | 67 % | +4.3 % | +0.483 % | 2.73 | 1.6 % |
| US500 | HOUR_4 | Regel short | 1.0/3.0 | 7 | 57 % | +4.3 % | +0.617 % | 3.20 | 1.0 % |
| US100 | HOUR_4 | Regel long+short | 1.5/2.0 | 9 | 56 % | +4.3 % | +0.480 % | 1.77 | 3.9 % |
| OIL_CRUDE | HOUR_4 | KI long 60% | 2.0/4.0 | 19 | 42 % | +4.3 % | +0.226 % | 1.13 | 15.8 % |
| DE40 | HOUR | Regel long | 1.5/2.0 | 21 | 67 % | +4.3 % | +0.203 % | 2.41 | 1.0 % |
| US100 | HOUR_4 | KI long+short 55% | 1.5/2.0 | 41 | 51 % | +4.3 % | +0.104 % | 1.12 | 11.6 % |
| OIL_CRUDE | HOUR_4 | KI long+short 60% | 1.5/4.5 | 18 | 33 % | +4.2 % | +0.236 % | 1.17 | 7.5 % |
| OIL_CRUDE | MINUTE_15 | Regel long | 1.5/2.0 | 57 | 51 % | +4.2 % | +0.073 % | 1.25 | 2.6 % |
| DE40 | HOUR | Regel long+short | 1.0/3.0 | 38 | 39 % | +4.1 % | +0.109 % | 1.63 | 2.7 % |
| DE40 | HOUR_4 | KI long 60% | 2.0/4.0 | 12 | 42 % | +4.1 % | +0.343 % | 1.54 | 3.1 % |
| OIL_CRUDE | HOUR | Regel long | 1.5/4.5 | 32 | 31 % | +4.1 % | +0.128 % | 1.20 | 8.7 % |
| DE40 | HOUR_4 | KI long 60% | 1.5/4.5 | 7 | 43 % | +4.1 % | +0.579 % | 2.15 | 3.0 % |
| US100 | HOUR_4 | KI long 60% | 1.0/3.0 | 11 | 27 % | +4.0 % | +0.368 % | 1.38 | 7.9 % |
| US100 | HOUR_4 | Regel long+short | 1.0/3.0 | 8 | 38 % | +4.0 % | +0.506 % | 1.78 | 2.9 % |
| US500 | HOUR_4 | Regel long+short | 2.0/4.0 | 8 | 50 % | +4.0 % | +0.497 % | 1.79 | 5.1 % |
| BTCUSD | HOUR_4 | Regel short | 1.0/3.0 | 14 | 43 % | +4.0 % | +0.283 % | 1.30 | 3.7 % |
| US500 | HOUR | Regel short | 1.5/2.0 | 25 | 64 % | +3.9 % | +0.155 % | 2.01 | 1.3 % |
| OIL_CRUDE | MINUTE_15 | Regel long | 1.0/3.0 | 58 | 36 % | +3.9 % | +0.066 % | 1.26 | 4.8 % |
| DE40 | MINUTE_15 | Regel long+short | 1.5/4.5 | 90 | 42 % | +3.7 % | +0.042 % | 1.36 | 2.6 % |
| DE40 | HOUR | Regel short | 1.5/2.0 | 22 | 64 % | +3.7 % | +0.167 % | 2.17 | 0.8 % |
| OIL_CRUDE | MINUTE_15 | Regel long | 2.0/4.0 | 54 | 48 % | +3.6 % | +0.067 % | 1.19 | 4.0 % |
| OIL_CRUDE | HOUR | Regel long+short | 1.5/4.5 | 46 | 35 % | +3.6 % | +0.078 % | 1.11 | 11.4 % |
| OIL_CRUDE | MINUTE_15 | Regel long+short | 2.0/4.0 | 91 | 44 % | +3.6 % | +0.040 % | 1.10 | 6.3 % |
| DE40 | HOUR_4 | Regel long+short | 1.0/3.0 | 14 | 43 % | +3.6 % | +0.256 % | 1.72 | 3.6 % |
| GOLD | HOUR | KI long+short 55% | 2.0/4.0 | 75 | 45 % | +3.6 % | +0.047 % | 1.10 | 6.6 % |
| US100 | HOUR_4 | Regel long | 1.5/4.5 | 5 | 40 % | +3.5 % | +0.704 % | 1.75 | 4.7 % |
| US500 | HOUR_4 | KI long+short 55% | 1.0/3.0 | 17 | 41 % | +3.5 % | +0.203 % | 1.47 | 3.9 % |
| BTCUSD | MINUTE_15 | Regel long+short | 1.5/4.5 | 107 | 42 % | +3.4 % | +0.032 % | 1.10 | 6.6 % |
| SILVER | HOUR | KI long+short 55% | 1.0/3.0 | 30 | 33 % | +3.4 % | +0.114 % | 1.21 | 6.7 % |
| OIL_CRUDE | HOUR_4 | Regel long | 2.0/4.0 | 5 | 60 % | +3.3 % | +0.670 % | 1.51 | 6.5 % |
| DE40 | HOUR | KI long+short 55% | 1.5/2.0 | 141 | 49 % | +3.3 % | +0.024 % | 1.10 | 5.9 % |
| US500 | MINUTE_15 | Regel short | 2.0/4.0 | 66 | 38 % | +3.3 % | +0.049 % | 1.37 | 2.3 % |
| EURUSD | HOUR | KI long+short 55% | 1.0/3.0 | 64 | 50 % | +3.3 % | +0.051 % | 1.69 | 0.7 % |
| OIL_CRUDE | HOUR_4 | Regel long | 1.5/2.0 | 5 | 60 % | +3.2 % | +0.642 % | 1.63 | 2.7 % |
| US100 | MINUTE_15 | Regel short | 1.0/3.0 | 58 | 34 % | +3.2 % | +0.055 % | 1.37 | 2.2 % |
| DE40 | MINUTE_15 | Regel long | 1.5/2.0 | 57 | 54 % | +3.1 % | +0.054 % | 1.62 | 1.0 % |
| US100 | HOUR | Regel long+short | 1.0/3.0 | 59 | 29 % | +3.0 % | +0.051 % | 1.15 | 6.6 % |
| OIL_CRUDE | HOUR | Regel long+short | 1.5/2.0 | 49 | 47 % | +2.9 % | +0.058 % | 1.10 | 7.3 % |
| DE40 | HOUR_4 | Immer kaufen | 2.0/4.0 | 25 | 40 % | +2.8 % | +0.111 % | 1.16 | 7.4 % |
| OIL_CRUDE | MINUTE_15 | Regel long+short | 1.5/2.0 | 106 | 46 % | +2.7 % | +0.026 % | 1.08 | 4.6 % |
| OIL_CRUDE | MINUTE_15 | KI long+short 60% | 1.5/2.0 | 163 | 48 % | +2.6 % | +0.016 % | 1.05 | 10.8 % |
| BTCUSD | MINUTE_15 | KI long+short 60% | 1.5/4.5 | 85 | 40 % | +2.6 % | +0.031 % | 1.08 | 8.5 % |
| DE40 | HOUR_4 | Regel long | 1.5/4.5 | 9 | 44 % | +2.5 % | +0.276 % | 1.56 | 3.4 % |
| SILVER | HOUR | Regel long | 1.0/3.0 | 31 | 29 % | +2.4 % | +0.077 % | 1.13 | 7.0 % |
| EURUSD | HOUR_4 | Regel short | 1.5/4.5 | 5 | 80 % | +2.4 % | +0.478 % | 6.05 | 0.5 % |
| EURUSD | HOUR | KI long+short 60% | 1.0/3.0 | 50 | 46 % | +2.4 % | +0.048 % | 1.65 | 0.9 % |
| DE40 | MINUTE_15 | Regel long+short | 2.0/4.0 | 86 | 44 % | +2.4 % | +0.027 % | 1.20 | 3.0 % |
| DE40 | HOUR_4 | Regel long+short | 1.5/4.5 | 13 | 38 % | +2.3 % | +0.179 % | 1.32 | 7.3 % |
| GOLD | MINUTE_15 | Regel long+short | 2.0/4.0 | 82 | 49 % | +2.3 % | +0.028 % | 1.16 | 2.8 % |
| BTCUSD | MINUTE_15 | Regel short | 1.0/3.0 | 75 | 37 % | +2.3 % | +0.031 % | 1.13 | 4.0 % |
| SILVER | MINUTE_15 | Regel long | 2.0/4.0 | 55 | 38 % | +2.3 % | +0.042 % | 1.12 | 3.4 % |
| GOLD | MINUTE_15 | Regel short | 2.0/4.0 | 53 | 49 % | +2.3 % | +0.043 % | 1.24 | 2.9 % |
| US100 | HOUR_4 | Regel long | 2.0/4.0 | 5 | 40 % | +2.3 % | +0.457 % | 1.43 | 5.3 % |
| DE40 | MINUTE_15 | Regel long | 1.0/3.0 | 59 | 42 % | +2.3 % | +0.038 % | 1.43 | 1.1 % |
| DE40 | MINUTE_15 | Regel long+short | 1.0/3.0 | 100 | 39 % | +2.3 % | +0.023 % | 1.24 | 1.3 % |
| DE40 | HOUR | KI long+short 60% | 1.5/4.5 | 41 | 34 % | +2.2 % | +0.055 % | 1.19 | 1.8 % |
| DE40 | HOUR | Regel short | 1.5/4.5 | 22 | 36 % | +2.2 % | +0.101 % | 1.40 | 1.9 % |
| US500 | MINUTE_15 | Regel short | 1.5/4.5 | 67 | 31 % | +2.0 % | +0.030 % | 1.24 | 1.7 % |
| EURUSD | HOUR_4 | Regel short | 2.0/4.0 | 5 | 80 % | +2.0 % | +0.396 % | 4.19 | 0.6 % |
| US500 | HOUR_4 | Regel long | 1.0/3.0 | 6 | 33 % | +2.0 % | +0.326 % | 1.76 | 2.6 % |
| BTCUSD | HOUR | Regel short | 1.5/2.0 | 30 | 47 % | +2.0 % | +0.065 % | 1.11 | 6.1 % |
| GOLD | MINUTE_15 | Regel long | 1.5/2.0 | 52 | 54 % | +1.9 % | +0.037 % | 1.28 | 1.9 % |
| US100 | MINUTE_15 | Regel short | 1.5/2.0 | 57 | 47 % | +1.9 % | +0.033 % | 1.20 | 2.7 % |
| GOLD | HOUR | Regel short | 1.0/3.0 | 31 | 39 % | +1.9 % | +0.060 % | 1.20 | 3.8 % |
| EURUSD | HOUR_4 | KI long+short 55% | 1.5/2.0 | 39 | 54 % | +1.9 % | +0.048 % | 1.29 | 3.8 % |
| US500 | MINUTE_15 | KI long+short 60% | 1.5/4.5 | 89 | 42 % | +1.8 % | +0.021 % | 1.11 | 3.4 % |
| GOLD | HOUR_4 | Regel long+short | 1.0/3.0 | 11 | 45 % | +1.8 % | +0.161 % | 1.33 | 2.8 % |
| DE40 | HOUR | Regel short | 1.0/3.0 | 23 | 35 % | +1.8 % | +0.077 % | 1.41 | 1.6 % |
| US500 | HOUR_4 | Regel long | 1.5/4.5 | 6 | 33 % | +1.7 % | +0.289 % | 1.45 | 3.9 % |
| OIL_CRUDE | HOUR_4 | KI long 60% | 1.5/4.5 | 16 | 31 % | +1.7 % | +0.108 % | 1.07 | 11.9 % |
| BTCUSD | MINUTE_15 | Regel long+short | 1.5/2.0 | 107 | 49 % | +1.7 % | +0.016 % | 1.05 | 4.7 % |
| DE40 | HOUR | KI long+short 60% | 1.5/2.0 | 107 | 48 % | +1.7 % | +0.016 % | 1.07 | 5.6 % |
| DE40 | HOUR | Regel long | 1.0/3.0 | 22 | 36 % | +1.7 % | +0.075 % | 1.42 | 1.9 % |
| US100 | MINUTE_15 | Regel long+short | 1.5/4.5 | 93 | 33 % | +1.6 % | +0.017 % | 1.09 | 3.9 % |
| US500 | HOUR | Regel long+short | 1.5/2.0 | 40 | 48 % | +1.6 % | +0.040 % | 1.17 | 3.0 % |
| US500 | HOUR_4 | KI long+short 60% | 1.0/3.0 | 9 | 44 % | +1.6 % | +0.175 % | 1.35 | 3.0 % |
| SILVER | HOUR | KI long+short 55% | 2.0/4.0 | 71 | 44 % | +1.5 % | +0.021 % | 1.02 | 25.3 % |
| DE40 | HOUR | KI long 55% | 2.0/4.0 | 44 | 41 % | +1.5 % | +0.034 % | 1.09 | 5.2 % |
| GOLD | MINUTE_15 | Regel long+short | 1.5/2.0 | 93 | 49 % | +1.5 % | +0.016 % | 1.11 | 2.4 % |
| DE40 | HOUR | KI long 60% | 2.0/4.0 | 34 | 44 % | +1.4 % | +0.042 % | 1.11 | 5.1 % |
| DE40 | HOUR_4 | Regel long+short | 1.5/2.0 | 14 | 50 % | +1.4 % | +0.099 % | 1.22 | 4.4 % |
| OIL_CRUDE | HOUR_4 | Regel long | 1.5/4.5 | 5 | 40 % | +1.4 % | +0.277 % | 1.19 | 7.3 % |
| OIL_CRUDE | HOUR_4 | KI long+short 55% | 1.5/2.0 | 41 | 44 % | +1.4 % | +0.034 % | 1.03 | 10.8 % |
| DE40 | MINUTE_15 | Regel long+short | 1.5/2.0 | 92 | 48 % | +1.4 % | +0.015 % | 1.14 | 1.7 % |
| OIL_CRUDE | HOUR | Regel short | 1.5/4.5 | 30 | 33 % | +1.4 % | +0.045 % | 1.06 | 14.1 % |
| US100 | MINUTE_15 | Regel long+short | 2.0/4.0 | 83 | 41 % | +1.3 % | +0.016 % | 1.07 | 4.2 % |
| GOLD | MINUTE_15 | Regel long | 2.0/4.0 | 51 | 51 % | +1.3 % | +0.025 % | 1.15 | 1.9 % |
| SILVER | MINUTE_15 | Regel long | 1.5/4.5 | 57 | 35 % | +1.3 % | +0.023 % | 1.08 | 3.1 % |
| BTCUSD | HOUR_4 | KI long 55% | 2.0/4.0 | 12 | 42 % | +1.3 % | +0.107 % | 1.06 | 21.5 % |
| DE40 | HOUR | Regel short | 2.0/4.0 | 20 | 40 % | +1.3 % | +0.064 % | 1.22 | 1.8 % |
| SILVER | HOUR | KI long+short 60% | 1.0/3.0 | 19 | 32 % | +1.3 % | +0.066 % | 1.11 | 5.3 % |
| BTCUSD | HOUR_4 | KI long 55% | 1.0/3.0 | 10 | 30 % | +1.2 % | +0.121 % | 1.07 | 11.1 % |
| OIL_CRUDE | HOUR_4 | KI long 55% | 1.5/2.0 | 36 | 44 % | +1.2 % | +0.033 % | 1.03 | 9.2 % |
| OIL_CRUDE | MINUTE_15 | Regel long | 1.5/4.5 | 57 | 42 % | +1.2 % | +0.021 % | 1.06 | 5.1 % |
| GOLD | MINUTE_15 | Regel long | 1.5/4.5 | 52 | 46 % | +1.2 % | +0.023 % | 1.14 | 2.8 % |
| EURUSD | HOUR_4 | Regel short | 1.0/3.0 | 5 | 60 % | +1.1 % | +0.225 % | 3.05 | 0.3 % |
| DE40 | HOUR_4 | KI long+short 55% | 2.0/4.0 | 21 | 43 % | +1.1 % | +0.054 % | 1.09 | 4.2 % |
| SILVER | MINUTE_15 | Regel short | 2.0/4.0 | 56 | 43 % | +1.1 % | +0.020 % | 1.06 | 4.8 % |
| EURUSD | HOUR | KI long+short 60% | 1.5/4.5 | 53 | 42 % | +1.1 % | +0.020 % | 1.17 | 1.3 % |
| EURUSD | HOUR | KI long 55% | 1.0/3.0 | 38 | 42 % | +1.1 % | +0.028 % | 1.32 | 0.7 % |
| EURUSD | HOUR_4 | KI long+short 60% | 1.5/2.0 | 29 | 52 % | +1.0 % | +0.036 % | 1.20 | 3.5 % |
| DE40 | HOUR | KI long+short 55% | 1.5/4.5 | 60 | 33 % | +1.0 % | +0.017 % | 1.06 | 3.1 % |
| US500 | HOUR_4 | Regel long | 1.5/2.0 | 6 | 50 % | +1.0 % | +0.170 % | 1.32 | 2.5 % |
| OIL_CRUDE | HOUR | Regel long | 1.0/3.0 | 32 | 28 % | +1.0 % | +0.032 % | 1.06 | 5.9 % |
| OIL_CRUDE | HOUR_4 | Regel long+short | 1.0/3.0 | 9 | 33 % | +1.0 % | +0.110 % | 1.10 | 5.2 % |
| EURUSD | HOUR | KI long 60% | 1.0/3.0 | 28 | 43 % | +0.9 % | +0.032 % | 1.38 | 0.9 % |
| DE40 | HOUR | KI long+short 55% | 2.0/4.0 | 73 | 41 % | +0.9 % | +0.012 % | 1.03 | 6.8 % |
| EURUSD | HOUR_4 | Regel short | 1.5/2.0 | 5 | 80 % | +0.8 % | +0.170 % | 2.80 | 0.5 % |
| US500 | MINUTE_15 | KI long+short 55% | 2.0/4.0 | 161 | 43 % | +0.8 % | +0.005 % | 1.03 | 6.8 % |
| EURUSD | HOUR | KI long+short 55% | 1.5/4.5 | 68 | 38 % | +0.8 % | +0.012 % | 1.10 | 1.9 % |
| DE40 | MINUTE_15 | KI long 60% | 1.0/3.0 | 23 | 43 % | +0.7 % | +0.032 % | 1.29 | 1.6 % |
| US100 | MINUTE_15 | Regel long+short | 1.5/2.0 | 96 | 43 % | +0.7 % | +0.008 % | 1.04 | 3.5 % |
| US100 | HOUR_4 | KI long+short 60% | 1.5/2.0 | 39 | 46 % | +0.7 % | +0.017 % | 1.02 | 10.2 % |
| GOLD | HOUR | Regel short | 1.5/4.5 | 29 | 41 % | +0.6 % | +0.022 % | 1.05 | 5.6 % |
| US100 | HOUR | Regel long+short | 2.0/4.0 | 42 | 40 % | +0.6 % | +0.015 % | 1.03 | 8.0 % |
| BTCUSD | MINUTE_15 | Regel long+short | 2.0/4.0 | 95 | 45 % | +0.6 % | +0.006 % | 1.02 | 9.7 % |
| SILVER | HOUR | KI long+short 55% | 1.5/2.0 | 128 | 45 % | +0.5 % | +0.004 % | 1.01 | 23.6 % |
| US500 | HOUR | Regel long+short | 1.0/3.0 | 46 | 30 % | +0.5 % | +0.010 % | 1.05 | 4.5 % |
| OIL_CRUDE | HOUR | KI long 60% | 1.0/3.0 | 12 | 33 % | +0.4 % | +0.037 % | 1.08 | 4.7 % |
| GOLD | HOUR_4 | KI long 55% | 1.0/3.0 | 12 | 25 % | +0.4 % | +0.036 % | 1.06 | 4.4 % |
| GOLD | HOUR | Regel long+short | 1.0/3.0 | 54 | 31 % | +0.4 % | +0.008 % | 1.02 | 3.7 % |
| OIL_CRUDE | MINUTE_15 | Regel long+short | 1.0/3.0 | 112 | 31 % | +0.4 % | +0.004 % | 1.01 | 6.7 % |
| DE40 | HOUR | KI long+short 60% | 2.0/4.0 | 57 | 40 % | +0.4 % | +0.007 % | 1.02 | 4.0 % |
| EURUSD | HOUR | Regel short | 2.0/4.0 | 28 | 46 % | +0.4 % | +0.015 % | 1.13 | 0.9 % |
| DE40 | MINUTE_15 | KI long+short 60% | 1.0/3.0 | 42 | 40 % | +0.4 % | +0.009 % | 1.08 | 2.2 % |
| GOLD | MINUTE_15 | Regel long | 1.0/3.0 | 53 | 38 % | +0.3 % | +0.006 % | 1.05 | 1.9 % |
| DE40 | HOUR_4 | Regel short | 1.5/2.0 | 8 | 50 % | +0.3 % | +0.037 % | 1.08 | 2.8 % |
| BTCUSD | HOUR | Regel long | 1.5/2.0 | 26 | 42 % | +0.3 % | +0.011 % | 1.02 | 7.5 % |
| DE40 | MINUTE_15 | Regel short | 1.0/3.0 | 56 | 36 % | +0.3 % | +0.005 % | 1.05 | 1.3 % |
| US500 | HOUR_4 | Regel long | 2.0/4.0 | 6 | 33 % | +0.2 % | +0.033 % | 1.04 | 5.1 % |
| US500 | HOUR | Regel long | 2.0/4.0 | 27 | 33 % | +0.2 % | +0.007 % | 1.02 | 3.8 % |
| GOLD | MINUTE_15 | Regel short | 1.5/2.0 | 54 | 48 % | +0.1 % | +0.002 % | 1.01 | 1.4 % |
| US100 | HOUR_4 | Regel long | 1.5/2.0 | 5 | 40 % | +0.1 % | +0.020 % | 1.02 | 4.7 % |
| EURUSD | MINUTE_15 | Regel short | 1.5/4.5 | 57 | 42 % | +0.1 % | +0.002 % | 1.03 | 0.7 % |
| DE40 | HOUR_4 | KI long 55% | 1.0/3.0 | 13 | 31 % | +0.1 % | +0.006 % | 1.02 | 2.2 % |
| US500 | HOUR | Regel long | 1.5/4.5 | 29 | 28 % | +0.1 % | +0.002 % | 1.01 | 3.3 % |
| EURUSD | HOUR | KI long 60% | 1.5/4.5 | 25 | 36 % | +0.1 % | +0.002 % | 1.02 | 1.1 % |
| US100 | HOUR | Regel long+short | 1.5/2.0 | 50 | 42 % | +0.1 % | +0.001 % | 1.00 | 6.7 % |
| US500 | MINUTE_15 | Regel short | 1.0/3.0 | 70 | 26 % | +0.0 % | +0.000 % | 1.00 | 2.1 % |
| EURUSD | MINUTE_15 | Regel short | 1.0/3.0 | 58 | 43 % | -0.0 % | -0.000 % | 1.00 | 0.6 % |
| GOLD | HOUR | KI long+short 60% | 1.0/3.0 | 38 | 32 % | -0.0 % | -0.001 % | 1.00 | 3.1 % |
| EURUSD | HOUR | KI long 55% | 1.5/4.5 | 38 | 34 % | -0.1 % | -0.001 % | 0.99 | 1.4 % |
| DE40 | HOUR | KI long 60% | 1.5/2.0 | 55 | 45 % | -0.1 % | -0.001 % | 0.99 | 4.3 % |
| SILVER | HOUR | Regel short | 2.0/4.0 | 26 | 38 % | -0.1 % | -0.004 % | 1.00 | 13.4 % |
| EURUSD | HOUR_4 | KI long 60% | 1.0/3.0 | 4 | 25 % | -0.1 % | -0.028 % | 0.86 | 0.5 % |
| EURUSD | HOUR_4 | KI long+short 60% | 1.0/3.0 | 4 | 25 % | -0.1 % | -0.028 % | 0.86 | 0.5 % |
| US500 | HOUR | Regel short | 1.0/3.0 | 27 | 33 % | -0.1 % | -0.006 % | 0.97 | 4.0 % |
| DE40 | HOUR | KI long 60% | 1.5/4.5 | 25 | 32 % | -0.2 % | -0.007 % | 0.98 | 1.9 % |
| SILVER | MINUTE_15 | Regel long | 1.5/2.0 | 57 | 39 % | -0.2 % | -0.003 % | 0.99 | 3.5 % |
| GOLD | HOUR | Regel short | 1.5/2.0 | 30 | 47 % | -0.2 % | -0.007 % | 0.98 | 5.6 % |
| SILVER | HOUR_4 | KI long+short 55% | 1.5/2.0 | 43 | 42 % | -0.3 % | -0.006 % | 1.00 | 24.2 % |
| BTCUSD | MINUTE_15 | KI long 60% | 1.5/4.5 | 56 | 39 % | -0.3 % | -0.005 % | 0.99 | 7.6 % |
| EURUSD | HOUR | Regel short | 1.0/3.0 | 35 | 34 % | -0.3 % | -0.009 % | 0.91 | 1.3 % |
| US500 | MINUTE_15 | Regel short | 1.5/2.0 | 67 | 43 % | -0.3 % | -0.005 % | 0.95 | 1.4 % |
| EURUSD | HOUR_4 | Regel long+short | 1.0/3.0 | 10 | 30 % | -0.4 % | -0.035 % | 0.83 | 0.9 % |
| EURUSD | HOUR_4 | KI long 55% | 1.0/3.0 | 5 | 20 % | -0.4 % | -0.073 % | 0.65 | 0.6 % |
| US500 | MINUTE_15 | KI long 60% | 1.5/4.5 | 63 | 40 % | -0.4 % | -0.006 % | 0.97 | 5.2 % |
| GOLD | HOUR | Regel long+short | 1.5/4.5 | 42 | 38 % | -0.4 % | -0.010 % | 0.98 | 5.3 % |
| US500 | HOUR | Regel long | 1.0/3.0 | 29 | 24 % | -0.4 % | -0.014 % | 0.94 | 3.3 % |
| US100 | HOUR | KI long+short 55% | 1.5/4.5 | 67 | 30 % | -0.4 % | -0.006 % | 0.99 | 9.0 % |
| US500 | MINUTE_15 | Regel long+short | 2.0/4.0 | 98 | 39 % | -0.5 % | -0.005 % | 0.97 | 3.0 % |
| GOLD | HOUR_4 | KI long 60% | 1.0/3.0 | 9 | 22 % | -0.5 % | -0.055 % | 0.92 | 5.4 % |
| EURUSD | HOUR | KI long+short 60% | 2.0/4.0 | 66 | 41 % | -0.5 % | -0.008 % | 0.94 | 3.0 % |
| GOLD | MINUTE_15 | KI long 60% | 1.5/4.5 | 53 | 45 % | -0.5 % | -0.010 % | 0.95 | 6.0 % |
| EURUSD | HOUR_4 | KI long+short 55% | 1.0/3.0 | 9 | 22 % | -0.5 % | -0.058 % | 0.72 | 0.9 % |
| EURUSD | MINUTE_15 | Regel short | 2.0/4.0 | 57 | 44 % | -0.5 % | -0.009 % | 0.87 | 1.0 % |
| DE40 | HOUR | KI long 55% | 1.0/3.0 | 22 | 27 % | -0.5 % | -0.024 % | 0.90 | 2.1 % |
| EURUSD | MINUTE_15 | Regel short | 1.5/2.0 | 57 | 53 % | -0.6 % | -0.010 % | 0.80 | 1.1 % |
| OIL_CRUDE | HOUR_4 | KI long 60% | 1.0/3.0 | 7 | 29 % | -0.6 % | -0.088 % | 0.92 | 4.8 % |
| OIL_CRUDE | HOUR_4 | KI long+short 60% | 1.0/3.0 | 7 | 29 % | -0.6 % | -0.088 % | 0.92 | 4.8 % |
| SILVER | HOUR_4 | Immer kaufen | 1.0/3.0 | 47 | 23 % | -0.7 % | -0.014 % | 0.99 | 25.1 % |
| OIL_CRUDE | MINUTE_15 | KI long 60% | 1.0/3.0 | 39 | 33 % | -0.7 % | -0.018 % | 0.94 | 2.6 % |
| GOLD | MINUTE_15 | KI long+short 55% | 1.0/3.0 | 98 | 42 % | -0.7 % | -0.007 % | 0.96 | 4.0 % |
| DE40 | HOUR_4 | Regel short | 1.0/3.0 | 8 | 25 % | -0.7 % | -0.090 % | 0.82 | 3.9 % |
| GOLD | MINUTE_15 | Regel short | 1.5/4.5 | 54 | 41 % | -0.8 % | -0.014 % | 0.92 | 3.2 % |
| EURUSD | HOUR_4 | Regel long+short | 1.5/4.5 | 9 | 33 % | -0.8 % | -0.086 % | 0.67 | 1.3 % |
| DE40 | HOUR_4 | KI long+short 60% | 2.0/4.0 | 20 | 35 % | -0.8 % | -0.039 % | 0.95 | 4.2 % |
| SILVER | HOUR_4 | KI long 55% | 1.0/3.0 | 14 | 21 % | -0.8 % | -0.060 % | 0.95 | 8.0 % |
| DE40 | HOUR | KI long 60% | 1.0/3.0 | 13 | 23 % | -0.8 % | -0.065 % | 0.76 | 1.4 % |
| DE40 | HOUR_4 | Regel short | 1.5/4.5 | 8 | 25 % | -0.9 % | -0.109 % | 0.85 | 5.7 % |
| US100 | MINUTE_15 | Regel long+short | 1.0/3.0 | 100 | 29 % | -0.9 % | -0.009 % | 0.95 | 3.6 % |
| OIL_CRUDE | HOUR_4 | KI long+short 55% | 1.5/4.5 | 21 | 29 % | -0.9 % | -0.045 % | 0.97 | 8.7 % |
| EURUSD | MINUTE_15 | KI long 60% | 1.0/3.0 | 17 | 24 % | -1.0 % | -0.058 % | 0.24 | 1.0 % |
| EURUSD | HOUR | Regel short | 1.5/4.5 | 33 | 30 % | -1.0 % | -0.030 % | 0.76 | 1.6 % |
| GOLD | HOUR_4 | Regel long | 1.0/3.0 | 7 | 29 % | -1.0 % | -0.143 % | 0.77 | 3.2 % |
| DE40 | MINUTE_15 | Regel short | 1.5/4.5 | 55 | 35 % | -1.0 % | -0.019 % | 0.86 | 2.7 % |
| EURUSD | MINUTE_15 | KI long+short 60% | 1.0/3.0 | 34 | 32 % | -1.1 % | -0.032 % | 0.51 | 1.2 % |
| EURUSD | HOUR_4 | Regel long+short | 1.5/2.0 | 9 | 33 % | -1.1 % | -0.123 % | 0.52 | 1.9 % |
| EURUSD | HOUR_4 | Regel long+short | 2.0/4.0 | 8 | 38 % | -1.1 % | -0.141 % | 0.56 | 1.7 % |
| DE40 | HOUR_4 | KI long+short 60% | 1.0/3.0 | 13 | 23 % | -1.1 % | -0.087 % | 0.82 | 4.4 % |
| EURUSD | MINUTE_15 | KI long 55% | 1.0/3.0 | 30 | 37 % | -1.1 % | -0.038 % | 0.42 | 1.4 % |
| DE40 | MINUTE_15 | Regel short | 1.5/2.0 | 55 | 42 % | -1.1 % | -0.021 % | 0.82 | 1.6 % |
| DE40 | HOUR_4 | KI long 55% | 1.5/2.0 | 30 | 43 % | -1.2 % | -0.039 % | 0.93 | 5.5 % |
| SILVER | MINUTE_15 | Regel long+short | 2.0/4.0 | 83 | 37 % | -1.2 % | -0.014 % | 0.96 | 8.0 % |
| GOLD | MINUTE_15 | KI long+short 55% | 1.5/4.5 | 135 | 44 % | -1.2 % | -0.009 % | 0.96 | 9.5 % |
| GOLD | MINUTE_15 | Regel long+short | 1.0/3.0 | 99 | 35 % | -1.2 % | -0.012 % | 0.92 | 3.4 % |
| US100 | HOUR_4 | Regel long | 1.0/3.0 | 5 | 20 % | -1.2 % | -0.244 % | 0.73 | 4.5 % |
| US500 | MINUTE_15 | KI long+short 60% | 1.0/3.0 | 50 | 36 % | -1.2 % | -0.024 % | 0.85 | 4.8 % |
| OIL_CRUDE | HOUR | Immer kaufen | 1.0/3.0 | 159 | 29 % | -1.3 % | -0.008 % | 0.99 | 18.5 % |
| GOLD | MINUTE_15 | KI long+short 60% | 1.0/3.0 | 62 | 40 % | -1.3 % | -0.021 % | 0.88 | 5.0 % |
| OIL_CRUDE | HOUR_4 | KI long 55% | 2.0/4.0 | 19 | 37 % | -1.3 % | -0.070 % | 0.96 | 22.8 % |
| EURUSD | HOUR | KI long+short 55% | 2.0/4.0 | 81 | 42 % | -1.3 % | -0.016 % | 0.88 | 4.1 % |
| EURUSD | HOUR | Regel short | 1.5/2.0 | 33 | 42 % | -1.3 % | -0.041 % | 0.63 | 1.7 % |
| US500 | MINUTE_15 | Regel long+short | 1.5/4.5 | 112 | 31 % | -1.4 % | -0.012 % | 0.91 | 3.6 % |
| EURUSD | HOUR_4 | Regel long | 1.5/2.0 | 6 | 17 % | -1.4 % | -0.228 % | 0.26 | 1.8 % |
| GOLD | MINUTE_15 | KI long+short 60% | 1.5/4.5 | 93 | 45 % | -1.4 % | -0.016 % | 0.93 | 6.9 % |
| US100 | HOUR | KI long+short 60% | 1.5/4.5 | 54 | 28 % | -1.5 % | -0.027 % | 0.96 | 8.9 % |
| EURUSD | HOUR_4 | KI long+short 55% | 2.0/4.0 | 16 | 31 % | -1.5 % | -0.092 % | 0.70 | 3.5 % |
| DE40 | HOUR_4 | KI long 60% | 1.0/3.0 | 7 | 14 % | -1.5 % | -0.210 % | 0.60 | 3.2 % |
| DE40 | HOUR_4 | KI long+short 55% | 1.0/3.0 | 23 | 26 % | -1.5 % | -0.064 % | 0.85 | 3.4 % |
| EURUSD | MINUTE_15 | KI long+short 55% | 1.0/3.0 | 58 | 36 % | -1.5 % | -0.026 % | 0.59 | 1.8 % |
| BTCUSD | HOUR | Regel long+short | 1.0/3.0 | 50 | 28 % | -1.6 % | -0.031 % | 0.94 | 8.8 % |
| GOLD | HOUR | KI long+short 60% | 1.5/4.5 | 54 | 33 % | -1.6 % | -0.029 % | 0.94 | 8.2 % |
| DE40 | HOUR | KI long+short 60% | 1.0/3.0 | 22 | 23 % | -1.6 % | -0.072 % | 0.71 | 3.2 % |
| EURUSD | HOUR | Regel long+short | 1.5/2.0 | 50 | 42 % | -1.6 % | -0.032 % | 0.70 | 2.0 % |
| SILVER | MINUTE_15 | Regel short | 1.5/4.5 | 58 | 36 % | -1.6 % | -0.028 % | 0.92 | 5.2 % |
| GOLD | HOUR_4 | Regel long | 1.5/4.5 | 7 | 29 % | -1.6 % | -0.229 % | 0.75 | 4.9 % |
| GOLD | HOUR | Regel long+short | 2.0/4.0 | 38 | 45 % | -1.6 % | -0.043 % | 0.91 | 7.7 % |
| EURUSD | HOUR_4 | Regel long | 1.0/3.0 | 6 | 0 % | -1.7 % | -0.280 % | 0.00 | 1.7 % |
| US100 | HOUR | KI long 60% | 1.5/4.5 | 36 | 31 % | -1.7 % | -0.047 % | 0.93 | 10.8 % |
| GOLD | HOUR | Regel long+short | 1.5/2.0 | 44 | 43 % | -1.7 % | -0.039 % | 0.90 | 5.0 % |
| EURUSD | HOUR_4 | Regel long | 1.5/4.5 | 6 | 17 % | -1.7 % | -0.289 % | 0.06 | 1.8 % |
| SILVER | MINUTE_15 | Regel long+short | 1.5/4.5 | 88 | 34 % | -1.8 % | -0.020 % | 0.94 | 5.5 % |
| EURUSD | MINUTE_15 | KI long 60% | 1.5/4.5 | 21 | 19 % | -1.8 % | -0.085 % | 0.16 | 1.8 % |
| DE40 | MINUTE_15 | KI long 55% | 1.0/3.0 | 47 | 32 % | -1.8 % | -0.039 % | 0.71 | 4.1 % |
| EURUSD | HOUR | KI long+short 60% | 1.5/2.0 | 111 | 49 % | -1.9 % | -0.017 % | 0.84 | 4.0 % |
| US100 | MINUTE_15 | Regel long | 1.5/2.0 | 63 | 41 % | -1.9 % | -0.030 % | 0.84 | 4.8 % |
| SILVER | MINUTE_15 | KI long+short 55% | 2.0/4.0 | 190 | 44 % | -1.9 % | -0.010 % | 0.97 | 14.9 % |
| EURUSD | HOUR | Regel long | 1.5/2.0 | 34 | 32 % | -1.9 % | -0.057 % | 0.52 | 2.2 % |
| GOLD | HOUR_4 | Regel long+short | 1.5/2.0 | 11 | 45 % | -2.0 % | -0.179 % | 0.76 | 4.2 % |
| EURUSD | MINUTE_15 | KI long+short 60% | 1.5/4.5 | 47 | 34 % | -2.0 % | -0.043 % | 0.48 | 2.8 % |
| GOLD | HOUR | Regel short | 2.0/4.0 | 28 | 43 % | -2.1 % | -0.074 % | 0.86 | 7.9 % |
| GOLD | MINUTE_15 | Regel long+short | 1.5/4.5 | 90 | 40 % | -2.1 % | -0.023 % | 0.87 | 4.4 % |
| DE40 | HOUR | KI long+short 55% | 1.0/3.0 | 37 | 24 % | -2.1 % | -0.056 % | 0.76 | 4.0 % |
| EURUSD | MINUTE_15 | Regel long+short | 1.5/4.5 | 93 | 32 % | -2.1 % | -0.022 % | 0.67 | 2.8 % |
| EURUSD | MINUTE_15 | Regel long+short | 2.0/4.0 | 84 | 37 % | -2.1 % | -0.025 % | 0.67 | 2.7 % |
| EURUSD | HOUR | Regel long+short | 2.0/4.0 | 42 | 33 % | -2.1 % | -0.050 % | 0.64 | 2.7 % |
| EURUSD | MINUTE_15 | Regel long | 1.0/3.0 | 59 | 22 % | -2.1 % | -0.036 % | 0.42 | 2.5 % |
| EURUSD | MINUTE_15 | KI long 55% | 1.5/4.5 | 32 | 25 % | -2.1 % | -0.067 % | 0.22 | 2.1 % |
| EURUSD | MINUTE_15 | KI long 60% | 2.0/4.0 | 28 | 36 % | -2.1 % | -0.076 % | 0.22 | 2.2 % |
| BTCUSD | HOUR | KI long 60% | 1.0/3.0 | 4 | 25 % | -2.2 % | -0.538 % | 0.22 | 2.8 % |
| OIL_CRUDE | MINUTE_15 | KI long+short 60% | 1.0/3.0 | 42 | 31 % | -2.2 % | -0.052 % | 0.83 | 3.9 % |
| EURUSD | HOUR | Regel long+short | 1.0/3.0 | 58 | 26 % | -2.2 % | -0.037 % | 0.64 | 2.3 % |
| BTCUSD | HOUR | Regel long | 1.5/4.5 | 26 | 31 % | -2.2 % | -0.083 % | 0.88 | 11.7 % |
| OIL_CRUDE | MINUTE_15 | Regel long+short | 1.5/4.5 | 101 | 37 % | -2.2 % | -0.022 % | 0.94 | 7.9 % |
| SILVER | HOUR_4 | Regel long+short | 2.0/4.0 | 10 | 50 % | -2.2 % | -0.221 % | 0.84 | 7.5 % |
| EURUSD | MINUTE_15 | KI long+short 60% | 2.0/4.0 | 79 | 42 % | -2.2 % | -0.028 % | 0.64 | 2.5 % |
| US500 | MINUTE_15 | KI long 60% | 1.0/3.0 | 42 | 31 % | -2.2 % | -0.053 % | 0.70 | 4.8 % |
| EURUSD | MINUTE_15 | Regel long | 2.0/4.0 | 55 | 31 % | -2.2 % | -0.041 % | 0.49 | 2.7 % |
| EURUSD | HOUR_4 | KI long+short 60% | 1.5/4.5 | 14 | 14 % | -2.2 % | -0.160 % | 0.49 | 3.2 % |
| SILVER | HOUR | KI long+short 60% | 1.5/2.0 | 99 | 43 % | -2.2 % | -0.023 % | 0.97 | 20.4 % |
| EURUSD | MINUTE_15 | Regel long | 1.5/4.5 | 58 | 26 % | -2.2 % | -0.039 % | 0.48 | 2.6 % |
| GOLD | HOUR_4 | KI long+short 55% | 1.0/3.0 | 21 | 24 % | -2.3 % | -0.108 % | 0.85 | 6.4 % |
| EURUSD | HOUR | KI long 60% | 2.0/4.0 | 40 | 32 % | -2.3 % | -0.057 % | 0.66 | 2.9 % |
| SILVER | HOUR_4 | KI long+short 55% | 1.0/3.0 | 19 | 21 % | -2.3 % | -0.120 % | 0.90 | 8.0 % |
| GOLD | MINUTE_15 | Regel short | 1.0/3.0 | 54 | 31 % | -2.3 % | -0.042 % | 0.73 | 3.3 % |
| DE40 | HOUR_4 | KI long+short 55% | 1.5/4.5 | 16 | 31 % | -2.3 % | -0.144 % | 0.75 | 5.1 % |
| EURUSD | HOUR_4 | Regel long | 2.0/4.0 | 6 | 17 % | -2.3 % | -0.387 % | 0.04 | 2.4 % |
| DE40 | HOUR_4 | Immer kaufen | 1.0/3.0 | 52 | 25 % | -2.3 % | -0.045 % | 0.90 | 7.6 % |
| DE40 | HOUR | Immer kaufen | 1.5/4.5 | 120 | 32 % | -2.3 % | -0.019 % | 0.94 | 10.4 % |
| EURUSD | MINUTE_15 | KI long 60% | 1.5/2.0 | 45 | 31 % | -2.3 % | -0.052 % | 0.31 | 2.3 % |
| DE40 | MINUTE_15 | KI long+short 55% | 1.0/3.0 | 78 | 33 % | -2.4 % | -0.030 % | 0.77 | 5.6 % |
| DE40 | HOUR | Immer kaufen | 2.0/4.0 | 100 | 40 % | -2.4 % | -0.024 % | 0.93 | 12.7 % |
| US500 | HOUR | KI long+short 60% | 2.0/4.0 | 72 | 38 % | -2.4 % | -0.034 % | 0.92 | 9.9 % |
| EURUSD | MINUTE_15 | Regel long+short | 1.0/3.0 | 102 | 30 % | -2.4 % | -0.024 % | 0.58 | 2.9 % |
| BTCUSD | MINUTE_15 | KI long+short 60% | 2.0/4.0 | 116 | 43 % | -2.4 % | -0.021 % | 0.95 | 20.6 % |
| DE40 | MINUTE_15 | Regel short | 2.0/4.0 | 54 | 35 % | -2.4 % | -0.045 % | 0.72 | 3.7 % |
| EURUSD | HOUR_4 | KI long 55% | 1.5/2.0 | 29 | 34 % | -2.5 % | -0.085 % | 0.62 | 3.9 % |
| EURUSD | HOUR_4 | KI long 60% | 1.5/2.0 | 20 | 30 % | -2.5 % | -0.124 % | 0.49 | 3.5 % |
| GOLD | MINUTE_15 | KI long 60% | 1.0/3.0 | 39 | 33 % | -2.5 % | -0.064 % | 0.61 | 4.0 % |
| EURUSD | HOUR | Regel long+short | 1.5/4.5 | 49 | 27 % | -2.5 % | -0.051 % | 0.61 | 3.2 % |
| EURUSD | MINUTE_15 | Regel long | 1.5/2.0 | 58 | 31 % | -2.5 % | -0.044 % | 0.39 | 2.7 % |
| EURUSD | HOUR | KI long+short 55% | 1.5/2.0 | 142 | 48 % | -2.6 % | -0.018 % | 0.83 | 4.7 % |
| GOLD | HOUR | KI long+short 55% | 1.5/2.0 | 139 | 47 % | -2.6 % | -0.019 % | 0.95 | 15.1 % |
| US100 | HOUR_4 | KI long 55% | 1.5/2.0 | 25 | 40 % | -2.6 % | -0.104 % | 0.90 | 10.6 % |
| GOLD | HOUR_4 | Regel long | 1.5/2.0 | 7 | 29 % | -2.7 % | -0.381 % | 0.58 | 3.5 % |
| EURUSD | MINUTE_15 | Regel long+short | 1.5/2.0 | 94 | 41 % | -2.7 % | -0.028 % | 0.53 | 3.0 % |
| EURUSD | HOUR | Regel long | 1.0/3.0 | 36 | 14 % | -2.7 % | -0.075 % | 0.37 | 2.7 % |
| OIL_CRUDE | MINUTE_15 | KI long+short 55% | 1.5/2.0 | 271 | 46 % | -2.7 % | -0.010 % | 0.97 | 20.0 % |
| US500 | HOUR_4 | Immer kaufen | 1.0/3.0 | 50 | 22 % | -2.7 % | -0.054 % | 0.90 | 8.1 % |
| OIL_CRUDE | MINUTE_15 | KI long 55% | 1.0/3.0 | 64 | 34 % | -2.7 % | -0.043 % | 0.85 | 6.9 % |
| US100 | HOUR_4 | KI long+short 60% | 1.5/4.5 | 18 | 33 % | -2.8 % | -0.154 % | 0.86 | 10.3 % |
| DE40 | HOUR_4 | Immer kaufen | 1.5/2.0 | 46 | 43 % | -2.8 % | -0.060 % | 0.89 | 8.5 % |
| US500 | HOUR | Regel long | 1.5/2.0 | 29 | 31 % | -2.8 % | -0.096 % | 0.67 | 3.1 % |
| OIL_CRUDE | HOUR | Regel short | 2.0/4.0 | 27 | 41 % | -2.8 % | -0.104 % | 0.88 | 14.7 % |
| SILVER | MINUTE_15 | Regel long | 1.0/3.0 | 60 | 28 % | -2.8 % | -0.047 % | 0.82 | 5.4 % |
| BTCUSD | HOUR | KI long+short 55% | 1.5/2.0 | 132 | 39 % | -2.9 % | -0.022 % | 0.97 | 20.7 % |
| US500 | MINUTE_15 | Regel long | 1.5/2.0 | 75 | 39 % | -2.9 % | -0.039 % | 0.69 | 2.9 % |
| SILVER | HOUR | Regel long | 1.5/2.0 | 30 | 37 % | -2.9 % | -0.097 % | 0.87 | 9.5 % |
| US100 | HOUR | KI long 55% | 1.5/4.5 | 44 | 32 % | -2.9 % | -0.066 % | 0.90 | 9.8 % |
| US500 | HOUR | KI long+short 55% | 1.5/4.5 | 75 | 31 % | -2.9 % | -0.039 % | 0.89 | 9.5 % |
| EURUSD | HOUR_4 | KI long 55% | 2.0/4.0 | 10 | 10 % | -2.9 % | -0.294 % | 0.21 | 3.7 % |
| DE40 | HOUR_4 | KI long 60% | 1.5/2.0 | 27 | 37 % | -2.9 % | -0.109 % | 0.81 | 5.6 % |
| BTCUSD | MINUTE_15 | Regel long+short | 1.0/3.0 | 122 | 33 % | -2.9 % | -0.024 % | 0.91 | 7.4 % |
| US500 | MINUTE_15 | Regel long | 1.0/3.0 | 76 | 25 % | -3.0 % | -0.039 % | 0.65 | 3.0 % |
| EURUSD | HOUR | Regel long | 2.0/4.0 | 33 | 24 % | -3.0 % | -0.090 % | 0.41 | 3.3 % |
| EURUSD | MINUTE_15 | KI long 55% | 2.0/4.0 | 45 | 36 % | -3.0 % | -0.067 % | 0.29 | 3.1 % |
| US500 | HOUR_4 | Immer kaufen | 1.5/4.5 | 33 | 21 % | -3.0 % | -0.092 % | 0.88 | 9.2 % |
| OIL_CRUDE | HOUR | Regel long | 2.0/4.0 | 32 | 31 % | -3.0 % | -0.095 % | 0.89 | 13.3 % |
| SILVER | MINUTE_15 | Regel short | 1.5/2.0 | 58 | 41 % | -3.1 % | -0.053 % | 0.84 | 5.4 % |
| EURUSD | HOUR_4 | KI long+short 55% | 1.5/4.5 | 16 | 12 % | -3.1 % | -0.192 % | 0.41 | 4.0 % |
| US100 | MINUTE_15 | Regel long | 1.0/3.0 | 62 | 27 % | -3.1 % | -0.050 % | 0.72 | 4.0 % |
| US100 | MINUTE_15 | Regel long | 2.0/4.0 | 58 | 40 % | -3.1 % | -0.054 % | 0.77 | 4.3 % |
| GOLD | MINUTE_15 | KI long 55% | 1.0/3.0 | 60 | 33 % | -3.1 % | -0.052 % | 0.70 | 4.7 % |
| DE40 | HOUR_4 | Regel short | 2.0/4.0 | 8 | 25 % | -3.2 % | -0.397 % | 0.57 | 7.4 % |
| OIL_CRUDE | MINUTE_15 | Regel short | 1.5/2.0 | 64 | 41 % | -3.2 % | -0.050 % | 0.86 | 4.9 % |
| US500 | MINUTE_15 | Regel long | 2.0/4.0 | 69 | 36 % | -3.2 % | -0.047 % | 0.69 | 3.2 % |
| BTCUSD | MINUTE_15 | KI long+short 60% | 1.0/3.0 | 65 | 32 % | -3.2 % | -0.050 % | 0.85 | 9.5 % |
| SILVER | MINUTE_15 | KI long+short 55% | 1.0/3.0 | 113 | 37 % | -3.3 % | -0.029 % | 0.90 | 11.2 % |
| EURUSD | MINUTE_15 | KI long+short 55% | 2.0/4.0 | 120 | 42 % | -3.3 % | -0.027 % | 0.63 | 4.0 % |
| EURUSD | HOUR | KI long 55% | 2.0/4.0 | 49 | 31 % | -3.3 % | -0.067 % | 0.58 | 4.0 % |
| DE40 | HOUR | KI long 55% | 1.5/2.0 | 77 | 44 % | -3.3 % | -0.043 % | 0.84 | 5.8 % |
| GOLD | HOUR | KI long+short 55% | 1.0/3.0 | 59 | 27 % | -3.3 % | -0.056 % | 0.84 | 7.4 % |
| EURUSD | MINUTE_15 | KI long+short 55% | 1.5/4.5 | 81 | 35 % | -3.4 % | -0.042 % | 0.43 | 3.8 % |
| DE40 | MINUTE_15 | KI long 60% | 1.5/2.0 | 81 | 43 % | -3.4 % | -0.042 % | 0.71 | 6.5 % |
| OIL_CRUDE | HOUR | KI long+short 60% | 1.0/3.0 | 17 | 24 % | -3.4 % | -0.200 % | 0.64 | 5.7 % |
| EURUSD | HOUR | Regel long | 1.5/4.5 | 34 | 18 % | -3.4 % | -0.100 % | 0.29 | 3.7 % |
| US500 | MINUTE_15 | Regel long+short | 1.5/2.0 | 112 | 39 % | -3.4 % | -0.031 % | 0.74 | 3.9 % |
| EURUSD | HOUR | KI long 60% | 1.5/2.0 | 65 | 38 % | -3.5 % | -0.053 % | 0.58 | 4.4 % |
| GOLD | MINUTE_15 | KI long 60% | 2.0/4.0 | 67 | 52 % | -3.5 % | -0.052 % | 0.76 | 6.2 % |
| EURUSD | HOUR_4 | KI long 60% | 1.5/4.5 | 10 | 0 % | -3.5 % | -0.352 % | 0.00 | 3.5 % |
| DE40 | MINUTE_15 | KI long 55% | 1.5/4.5 | 63 | 30 % | -3.6 % | -0.057 % | 0.67 | 6.8 % |
| OIL_CRUDE | HOUR_4 | Immer kaufen | 1.5/2.0 | 40 | 42 % | -3.6 % | -0.090 % | 0.93 | 20.4 % |
| OIL_CRUDE | HOUR | Regel long+short | 2.0/4.0 | 40 | 38 % | -3.6 % | -0.090 % | 0.89 | 14.5 % |
| US500 | HOUR_4 | Immer kaufen | 2.0/4.0 | 27 | 30 % | -3.6 % | -0.135 % | 0.85 | 10.6 % |
| US100 | HOUR_4 | KI long 55% | 1.5/4.5 | 14 | 29 % | -3.6 % | -0.260 % | 0.78 | 11.2 % |
| DE40 | MINUTE_15 | KI long 60% | 1.5/4.5 | 43 | 28 % | -3.6 % | -0.085 % | 0.54 | 6.3 % |
| GOLD | HOUR | KI long+short 60% | 1.5/2.0 | 119 | 46 % | -3.6 % | -0.031 % | 0.92 | 13.3 % |
| US100 | HOUR | KI long+short 55% | 1.0/3.0 | 49 | 22 % | -3.7 % | -0.075 % | 0.84 | 9.1 % |
| US500 | MINUTE_15 | KI long+short 55% | 1.0/3.0 | 85 | 29 % | -3.7 % | -0.043 % | 0.72 | 4.7 % |
| US500 | MINUTE_15 | KI long 55% | 1.5/4.5 | 92 | 33 % | -3.7 % | -0.040 % | 0.78 | 6.5 % |
| US500 | HOUR | KI long+short 55% | 1.0/3.0 | 68 | 31 % | -3.7 % | -0.054 % | 0.81 | 8.9 % |
| EURUSD | MINUTE_15 | KI long 55% | 1.5/2.0 | 66 | 27 % | -3.7 % | -0.056 % | 0.28 | 3.7 % |
| OIL_CRUDE | HOUR | Regel short | 1.5/2.0 | 30 | 40 % | -3.7 % | -0.125 % | 0.82 | 13.1 % |
| GOLD | HOUR_4 | KI long+short 55% | 2.0/4.0 | 21 | 38 % | -3.8 % | -0.179 % | 0.83 | 10.0 % |
| US500 | HOUR_4 | Immer kaufen | 1.5/2.0 | 47 | 40 % | -3.8 % | -0.080 % | 0.85 | 9.1 % |
| US500 | MINUTE_15 | KI long+short 60% | 2.0/4.0 | 125 | 38 % | -3.8 % | -0.030 % | 0.86 | 8.9 % |
| US500 | MINUTE_15 | KI long 55% | 1.0/3.0 | 61 | 28 % | -3.8 % | -0.063 % | 0.62 | 5.4 % |
| US500 | HOUR | KI long 55% | 1.5/4.5 | 61 | 31 % | -3.8 % | -0.063 % | 0.84 | 8.9 % |
| GOLD | MINUTE_15 | KI long+short 60% | 2.0/4.0 | 116 | 51 % | -3.9 % | -0.033 % | 0.86 | 10.7 % |
| BTCUSD | HOUR | Regel long | 2.0/4.0 | 24 | 38 % | -3.9 % | -0.163 % | 0.78 | 12.6 % |
| SILVER | HOUR_4 | KI long+short 60% | 1.0/3.0 | 12 | 17 % | -4.0 % | -0.330 % | 0.71 | 11.7 % |
| US100 | MINUTE_15 | Regel long | 1.5/4.5 | 62 | 32 % | -4.0 % | -0.064 % | 0.70 | 4.7 % |
| BTCUSD | HOUR_4 | Regel long+short | 1.5/2.0 | 19 | 42 % | -4.0 % | -0.213 % | 0.84 | 12.4 % |
| US500 | HOUR | KI long 60% | 1.0/3.0 | 35 | 26 % | -4.1 % | -0.117 % | 0.66 | 7.7 % |
| US500 | MINUTE_15 | Regel long+short | 1.0/3.0 | 122 | 24 % | -4.1 % | -0.034 % | 0.70 | 4.4 % |
| DE40 | HOUR | Immer kaufen | 1.0/3.0 | 180 | 28 % | -4.2 % | -0.023 % | 0.90 | 11.3 % |
| OIL_CRUDE | HOUR | Immer kaufen | 1.5/2.0 | 174 | 44 % | -4.2 % | -0.024 % | 0.96 | 23.5 % |
| DE40 | HOUR_4 | KI long+short 60% | 1.5/4.5 | 13 | 23 % | -4.3 % | -0.327 % | 0.53 | 5.9 % |
| BTCUSD | HOUR | KI long 60% | 1.5/4.5 | 15 | 27 % | -4.3 % | -0.285 % | 0.59 | 9.9 % |
| EURUSD | MINUTE_15 | KI long+short 60% | 1.5/2.0 | 125 | 39 % | -4.3 % | -0.034 % | 0.49 | 4.4 % |
| SILVER | MINUTE_15 | KI long+short 55% | 1.5/4.5 | 147 | 41 % | -4.3 % | -0.029 % | 0.91 | 15.3 % |
| EURUSD | HOUR_4 | KI long 55% | 1.5/4.5 | 12 | 0 % | -4.3 % | -0.362 % | 0.00 | 4.3 % |
| EURUSD | HOUR_4 | KI long 60% | 2.0/4.0 | 10 | 0 % | -4.4 % | -0.439 % | 0.00 | 4.4 % |
| US500 | MINUTE_15 | Regel long | 1.5/4.5 | 75 | 29 % | -4.4 % | -0.059 % | 0.58 | 4.4 % |
| GOLD | HOUR_4 | Regel long+short | 1.5/4.5 | 9 | 33 % | -4.5 % | -0.496 % | 0.43 | 4.9 % |
| EURUSD | HOUR | KI long 55% | 1.5/2.0 | 88 | 40 % | -4.5 % | -0.051 % | 0.58 | 5.1 % |
| US500 | HOUR | KI long 55% | 1.0/3.0 | 54 | 28 % | -4.5 % | -0.083 % | 0.74 | 9.3 % |
| SILVER | MINUTE_15 | KI long+short 60% | 1.5/4.5 | 114 | 43 % | -4.5 % | -0.040 % | 0.88 | 14.6 % |
| US500 | MINUTE_15 | KI long 60% | 2.0/4.0 | 92 | 38 % | -4.6 % | -0.050 % | 0.76 | 8.5 % |
| BTCUSD | MINUTE_15 | KI long+short 55% | 1.0/3.0 | 91 | 32 % | -4.7 % | -0.052 % | 0.84 | 10.6 % |
| SILVER | HOUR | KI long 60% | 1.0/3.0 | 5 | 0 % | -4.7 % | -0.940 % | 0.00 | 4.7 % |
| US100 | HOUR_4 | KI long+short 60% | 2.0/4.0 | 19 | 37 % | -4.8 % | -0.251 % | 0.81 | 13.2 % |
| GOLD | MINUTE_15 | KI long 55% | 1.5/4.5 | 82 | 41 % | -4.8 % | -0.058 % | 0.72 | 8.5 % |
| BTCUSD | HOUR_4 | Regel long+short | 1.0/3.0 | 20 | 30 % | -4.8 % | -0.239 % | 0.78 | 9.4 % |
| OIL_CRUDE | HOUR_4 | Regel long | 1.0/3.0 | 6 | 17 % | -4.8 % | -0.797 % | 0.42 | 8.2 % |
| GOLD | HOUR_4 | KI long+short 60% | 1.0/3.0 | 13 | 15 % | -4.8 % | -0.369 % | 0.54 | 6.6 % |
| EURUSD | HOUR_4 | KI long+short 60% | 2.0/4.0 | 15 | 13 % | -4.9 % | -0.329 % | 0.18 | 5.7 % |
| US100 | HOUR_4 | KI long 60% | 1.5/4.5 | 14 | 29 % | -5.0 % | -0.354 % | 0.71 | 11.2 % |
| OIL_CRUDE | HOUR_4 | KI long 55% | 1.0/3.0 | 10 | 20 % | -5.0 % | -0.501 % | 0.60 | 9.5 % |
| OIL_CRUDE | HOUR_4 | KI long+short 55% | 1.0/3.0 | 10 | 20 % | -5.0 % | -0.501 % | 0.60 | 9.5 % |
| US100 | HOUR_4 | KI long 60% | 1.5/2.0 | 24 | 33 % | -5.1 % | -0.213 % | 0.81 | 10.4 % |
| GOLD | HOUR | KI long+short 55% | 1.5/4.5 | 66 | 32 % | -5.1 % | -0.078 % | 0.85 | 14.6 % |
| GOLD | HOUR | KI long 60% | 1.0/3.0 | 19 | 16 % | -5.2 % | -0.274 % | 0.40 | 5.6 % |
| SILVER | HOUR_4 | Regel long+short | 1.0/3.0 | 16 | 25 % | -5.2 % | -0.326 % | 0.73 | 5.6 % |
| OIL_CRUDE | MINUTE_15 | Regel short | 2.0/4.0 | 64 | 39 % | -5.3 % | -0.082 % | 0.82 | 8.0 % |
| OIL_CRUDE | HOUR | Regel short | 1.0/3.0 | 31 | 19 % | -5.4 % | -0.173 % | 0.72 | 9.5 % |
| EURUSD | MINUTE_15 | KI long+short 55% | 1.5/2.0 | 214 | 45 % | -5.4 % | -0.025 % | 0.58 | 5.5 % |
| US500 | MINUTE_15 | KI long+short 55% | 1.5/4.5 | 123 | 33 % | -5.4 % | -0.044 % | 0.76 | 7.7 % |
| GOLD | HOUR | Regel long | 1.5/2.0 | 31 | 32 % | -5.4 % | -0.175 % | 0.61 | 5.6 % |
| US500 | HOUR | KI long+short 60% | 1.0/3.0 | 47 | 26 % | -5.4 % | -0.116 % | 0.63 | 8.3 % |
| BTCUSD | MINUTE_15 | KI long 55% | 1.5/4.5 | 79 | 38 % | -5.4 % | -0.069 % | 0.82 | 13.6 % |
| OIL_CRUDE | MINUTE_15 | KI long+short 55% | 1.0/3.0 | 76 | 33 % | -5.5 % | -0.073 % | 0.75 | 9.6 % |
| OIL_CRUDE | MINUTE_15 | Regel short | 1.0/3.0 | 64 | 25 % | -5.5 % | -0.086 % | 0.72 | 8.6 % |
| GOLD | HOUR | Regel long | 1.0/3.0 | 33 | 18 % | -5.6 % | -0.168 % | 0.56 | 6.2 % |
| US500 | MINUTE_15 | KI long 55% | 2.0/4.0 | 115 | 38 % | -5.6 % | -0.048 % | 0.76 | 9.1 % |
| DE40 | HOUR_4 | KI long+short 55% | 1.5/2.0 | 41 | 37 % | -5.7 % | -0.139 % | 0.76 | 11.3 % |
| SILVER | HOUR | Regel long+short | 1.5/4.5 | 42 | 31 % | -5.7 % | -0.136 % | 0.84 | 12.2 % |
| US100 | MINUTE_15 | KI long+short 60% | 1.0/3.0 | 52 | 27 % | -5.7 % | -0.110 % | 0.55 | 7.3 % |
| BTCUSD | HOUR | KI long 55% | 1.0/3.0 | 13 | 15 % | -5.8 % | -0.443 % | 0.34 | 7.9 % |
| GOLD | HOUR | KI long 55% | 2.0/4.0 | 47 | 38 % | -5.8 % | -0.123 % | 0.79 | 11.0 % |
| OIL_CRUDE | HOUR_4 | Immer kaufen | 1.5/4.5 | 27 | 26 % | -5.8 % | -0.216 % | 0.87 | 24.2 % |
| GOLD | HOUR | Regel long | 1.5/4.5 | 31 | 29 % | -5.9 % | -0.189 % | 0.59 | 6.5 % |
| GOLD | HOUR_4 | KI long+short 60% | 1.5/2.0 | 40 | 40 % | -5.9 % | -0.147 % | 0.83 | 13.9 % |
| SILVER | HOUR | KI long 55% | 1.0/3.0 | 11 | 9 % | -5.9 % | -0.535 % | 0.32 | 8.6 % |
| DE40 | MINUTE_15 | KI long 55% | 1.5/2.0 | 128 | 42 % | -6.0 % | -0.047 % | 0.69 | 8.9 % |
| GOLD | HOUR_4 | Regel long+short | 2.0/4.0 | 7 | 29 % | -6.0 % | -0.858 % | 0.12 | 6.0 % |
| OIL_CRUDE | MINUTE_15 | KI long 60% | 2.0/4.0 | 96 | 43 % | -6.0 % | -0.063 % | 0.86 | 9.2 % |
| DE40 | MINUTE_15 | KI long 60% | 2.0/4.0 | 66 | 36 % | -6.0 % | -0.092 % | 0.58 | 8.5 % |
| DE40 | MINUTE_15 | KI long+short 60% | 1.5/4.5 | 72 | 32 % | -6.1 % | -0.084 % | 0.51 | 8.8 % |
| EURUSD | HOUR_4 | Immer kaufen | 1.5/2.0 | 53 | 34 % | -6.1 % | -0.115 % | 0.54 | 6.6 % |
| BTCUSD | HOUR_4 | KI long 60% | 1.5/2.0 | 19 | 32 % | -6.1 % | -0.322 % | 0.78 | 23.7 % |
| DE40 | MINUTE_15 | KI long 55% | 2.0/4.0 | 91 | 37 % | -6.2 % | -0.068 % | 0.67 | 9.2 % |
| SILVER | MINUTE_15 | KI long 55% | 1.0/3.0 | 67 | 34 % | -6.3 % | -0.093 % | 0.63 | 8.9 % |
| GOLD | HOUR | Regel long | 2.0/4.0 | 29 | 34 % | -6.3 % | -0.216 % | 0.58 | 6.3 % |
| US100 | MINUTE_15 | KI long 60% | 2.0/4.0 | 82 | 39 % | -6.3 % | -0.077 % | 0.76 | 11.2 % |
| SILVER | MINUTE_15 | Regel short | 1.0/3.0 | 59 | 25 % | -6.4 % | -0.108 % | 0.65 | 8.5 % |
| US500 | HOUR | KI long+short 55% | 2.0/4.0 | 82 | 35 % | -6.4 % | -0.078 % | 0.80 | 10.3 % |
| OIL_CRUDE | MINUTE_15 | Regel short | 1.5/4.5 | 64 | 31 % | -6.4 % | -0.100 % | 0.76 | 8.1 % |
| SILVER | HOUR_4 | KI long+short 60% | 1.5/2.0 | 39 | 38 % | -6.5 % | -0.167 % | 0.89 | 22.4 % |
| US100 | HOUR_4 | KI long+short 55% | 1.5/4.5 | 19 | 32 % | -6.5 % | -0.344 % | 0.70 | 11.2 % |
| BTCUSD | HOUR | Regel long | 1.0/3.0 | 29 | 24 % | -6.5 % | -0.225 % | 0.62 | 9.5 % |
| SILVER | MINUTE_15 | Regel long+short | 1.5/2.0 | 89 | 37 % | -6.5 % | -0.073 % | 0.78 | 7.6 % |
| GOLD | HOUR_4 | Regel long | 2.0/4.0 | 6 | 17 % | -6.6 % | -1.093 % | 0.04 | 6.6 % |
| GOLD | HOUR_4 | KI long 55% | 2.0/4.0 | 14 | 36 % | -6.6 % | -0.469 % | 0.53 | 10.2 % |
| OIL_CRUDE | MINUTE_15 | KI long 55% | 1.5/4.5 | 82 | 37 % | -6.7 % | -0.081 % | 0.80 | 10.1 % |
| US100 | HOUR | Regel long | 1.0/3.0 | 32 | 16 % | -6.8 % | -0.212 % | 0.48 | 7.9 % |
| US100 | HOUR_4 | KI long+short 55% | 2.0/4.0 | 21 | 38 % | -6.9 % | -0.328 % | 0.73 | 13.8 % |
| OIL_CRUDE | HOUR | Regel long+short | 1.0/3.0 | 54 | 22 % | -7.0 % | -0.130 % | 0.78 | 12.9 % |
| US100 | HOUR_4 | Immer kaufen | 1.5/2.0 | 44 | 36 % | -7.0 % | -0.160 % | 0.84 | 16.9 % |
| SILVER | HOUR_4 | Regel long | 1.5/2.0 | 8 | 25 % | -7.1 % | -0.884 % | 0.44 | 7.1 % |
| US100 | MINUTE_15 | KI long+short 55% | 1.0/3.0 | 85 | 28 % | -7.1 % | -0.084 % | 0.65 | 10.2 % |
| GOLD | HOUR_4 | KI long 55% | 1.5/4.5 | 15 | 20 % | -7.1 % | -0.476 % | 0.51 | 10.3 % |
| SILVER | HOUR_4 | KI long 60% | 1.0/3.0 | 10 | 10 % | -7.2 % | -0.717 % | 0.39 | 11.7 % |
| GOLD | HOUR_4 | KI long 55% | 1.5/2.0 | 28 | 36 % | -7.2 % | -0.257 % | 0.70 | 11.7 % |
| SILVER | MINUTE_15 | KI long+short 60% | 1.0/3.0 | 87 | 38 % | -7.2 % | -0.083 % | 0.71 | 12.1 % |
| BTCUSD | MINUTE_15 | Regel long | 1.0/3.0 | 68 | 25 % | -7.2 % | -0.107 % | 0.66 | 9.8 % |
| US100 | HOUR | KI long 60% | 1.0/3.0 | 28 | 18 % | -7.3 % | -0.259 % | 0.55 | 8.9 % |
| US100 | MINUTE_15 | KI long 60% | 1.0/3.0 | 39 | 23 % | -7.3 % | -0.188 % | 0.30 | 7.7 % |
| US100 | HOUR_4 | Immer kaufen | 1.5/4.5 | 28 | 25 % | -7.3 % | -0.262 % | 0.76 | 15.5 % |
| OIL_CRUDE | HOUR_4 | Immer kaufen | 1.0/3.0 | 42 | 24 % | -7.4 % | -0.175 % | 0.85 | 21.7 % |
| SILVER | HOUR | Regel long | 2.0/4.0 | 28 | 32 % | -7.4 % | -0.263 % | 0.74 | 10.3 % |
| US100 | HOUR | Regel long | 2.0/4.0 | 30 | 27 % | -7.4 % | -0.248 % | 0.62 | 11.2 % |
| SILVER | MINUTE_15 | KI long 60% | 1.0/3.0 | 50 | 32 % | -7.5 % | -0.150 % | 0.44 | 8.5 % |
| US100 | HOUR | KI long+short 60% | 1.0/3.0 | 33 | 18 % | -7.6 % | -0.230 % | 0.58 | 8.4 % |
| US500 | HOUR | KI long 55% | 2.0/4.0 | 70 | 36 % | -7.6 % | -0.109 % | 0.75 | 10.5 % |
| GOLD | HOUR_4 | KI long 60% | 1.5/2.0 | 27 | 33 % | -7.7 % | -0.284 % | 0.67 | 14.4 % |
| EURUSD | HOUR_4 | Immer kaufen | 1.5/4.5 | 28 | 11 % | -7.8 % | -0.278 % | 0.16 | 7.8 % |
| US100 | HOUR | KI long+short 60% | 2.0/4.0 | 69 | 35 % | -7.9 % | -0.114 % | 0.84 | 16.5 % |
| DE40 | MINUTE_15 | KI long+short 60% | 1.5/2.0 | 159 | 40 % | -7.9 % | -0.050 % | 0.66 | 9.6 % |
| US100 | HOUR | Regel long | 1.5/2.0 | 32 | 28 % | -8.0 % | -0.249 % | 0.52 | 9.5 % |
| DE40 | MINUTE_15 | KI long+short 55% | 1.5/4.5 | 113 | 31 % | -8.0 % | -0.071 % | 0.57 | 10.7 % |
| US100 | HOUR | Regel long | 1.5/4.5 | 32 | 22 % | -8.1 % | -0.252 % | 0.55 | 10.4 % |
| BTCUSD | MINUTE_15 | KI long 60% | 1.0/3.0 | 40 | 28 % | -8.1 % | -0.204 % | 0.39 | 9.2 % |
| US100 | HOUR_4 | Immer kaufen | 1.0/3.0 | 43 | 19 % | -8.2 % | -0.190 % | 0.77 | 14.0 % |
| BTCUSD | HOUR_4 | Regel long+short | 1.5/4.5 | 18 | 33 % | -8.2 % | -0.457 % | 0.69 | 15.0 % |
| US500 | MINUTE_15 | KI long 60% | 1.5/2.0 | 106 | 38 % | -8.4 % | -0.079 % | 0.59 | 9.8 % |
| BTCUSD | HOUR_4 | KI long 60% | 1.5/4.5 | 4 | 0 % | -8.4 % | -2.100 % | 0.00 | 8.4 % |
| GOLD | HOUR | KI long 55% | 1.0/3.0 | 25 | 12 % | -8.5 % | -0.339 % | 0.29 | 8.5 % |
| US500 | HOUR | KI long 60% | 1.5/2.0 | 101 | 40 % | -8.5 % | -0.085 % | 0.74 | 10.5 % |
| US100 | HOUR | KI long 55% | 1.0/3.0 | 39 | 18 % | -8.7 % | -0.222 % | 0.58 | 9.5 % |
| SILVER | HOUR | KI long+short 60% | 2.0/4.0 | 61 | 39 % | -8.7 % | -0.143 % | 0.86 | 23.4 % |
| GOLD | MINUTE_15 | KI long 60% | 1.5/2.0 | 77 | 38 % | -8.8 % | -0.114 % | 0.51 | 9.4 % |
| EURUSD | HOUR_4 | Immer kaufen | 1.0/3.0 | 48 | 10 % | -8.9 % | -0.185 % | 0.25 | 8.9 % |
| SILVER | MINUTE_15 | Regel long+short | 1.0/3.0 | 101 | 26 % | -9.0 % | -0.089 % | 0.70 | 10.2 % |
| EURUSD | HOUR_4 | Immer kaufen | 2.0/4.0 | 24 | 8 % | -9.0 % | -0.375 % | 0.12 | 9.0 % |
| SILVER | HOUR | Regel long+short | 2.0/4.0 | 36 | 39 % | -9.1 % | -0.252 % | 0.75 | 17.5 % |
| SILVER | HOUR | Regel long | 1.5/4.5 | 29 | 24 % | -9.1 % | -0.313 % | 0.65 | 10.5 % |
| BTCUSD | MINUTE_15 | KI long+short 55% | 1.5/4.5 | 122 | 37 % | -9.1 % | -0.075 % | 0.81 | 18.1 % |
| BTCUSD | MINUTE_15 | KI long 55% | 1.0/3.0 | 51 | 27 % | -9.2 % | -0.180 % | 0.48 | 10.3 % |
| SILVER | MINUTE_15 | KI long 60% | 1.5/2.0 | 81 | 36 % | -9.3 % | -0.114 % | 0.65 | 11.2 % |
| US500 | HOUR | KI long+short 60% | 1.5/4.5 | 65 | 23 % | -9.3 % | -0.143 % | 0.66 | 12.9 % |
| US100 | HOUR_4 | KI long 55% | 2.0/4.0 | 16 | 31 % | -9.3 % | -0.582 % | 0.57 | 15.1 % |
| GOLD | HOUR_4 | KI long 60% | 2.0/4.0 | 11 | 18 % | -9.4 % | -0.857 % | 0.37 | 10.6 % |
| EURUSD | HOUR | Immer kaufen | 2.0/4.0 | 98 | 27 % | -9.5 % | -0.097 % | 0.45 | 10.0 % |
| EURUSD | HOUR | Immer kaufen | 1.5/4.5 | 115 | 23 % | -9.5 % | -0.083 % | 0.43 | 9.7 % |
| US500 | HOUR | KI long 60% | 2.0/4.0 | 59 | 29 % | -9.5 % | -0.161 % | 0.66 | 13.2 % |
| US500 | HOUR | Immer kaufen | 1.5/4.5 | 114 | 28 % | -9.5 % | -0.084 % | 0.76 | 12.9 % |
| SILVER | HOUR_4 | Regel long | 1.5/4.5 | 8 | 25 % | -9.5 % | -1.194 % | 0.25 | 9.5 % |
| GOLD | MINUTE_15 | KI long 55% | 2.0/4.0 | 94 | 40 % | -9.6 % | -0.102 % | 0.57 | 10.8 % |
| OIL_CRUDE | HOUR | KI long 55% | 2.0/4.0 | 65 | 38 % | -9.7 % | -0.149 % | 0.83 | 21.0 % |
| US100 | MINUTE_15 | KI long+short 55% | 1.5/4.5 | 126 | 33 % | -9.8 % | -0.078 % | 0.72 | 13.2 % |
| DE40 | MINUTE_15 | Immer kaufen | 2.0/4.0 | 291 | 41 % | -9.8 % | -0.034 % | 0.79 | 13.9 % |
| US100 | HOUR_4 | KI long 60% | 2.0/4.0 | 15 | 27 % | -9.8 % | -0.656 % | 0.55 | 15.1 % |
| US100 | MINUTE_15 | KI long 60% | 1.5/4.5 | 59 | 29 % | -10.0 % | -0.169 % | 0.50 | 12.7 % |
| GOLD | MINUTE_15 | KI long 55% | 1.5/2.0 | 127 | 39 % | -10.0 % | -0.079 % | 0.63 | 11.0 % |
| US100 | MINUTE_15 | KI long+short 60% | 2.0/4.0 | 110 | 35 % | -10.0 % | -0.091 % | 0.70 | 14.5 % |
| US100 | MINUTE_15 | KI long 55% | 1.5/4.5 | 87 | 34 % | -10.0 % | -0.115 % | 0.63 | 14.8 % |
| US500 | HOUR | KI long 60% | 1.5/4.5 | 54 | 22 % | -10.1 % | -0.186 % | 0.59 | 12.4 % |
| US100 | HOUR | KI long 60% | 1.5/2.0 | 74 | 38 % | -10.2 % | -0.138 % | 0.75 | 13.7 % |
| US100 | HOUR | KI long 55% | 1.5/2.0 | 86 | 40 % | -10.3 % | -0.120 % | 0.77 | 14.2 % |
| US100 | MINUTE_15 | KI long 55% | 1.0/3.0 | 62 | 23 % | -10.4 % | -0.168 % | 0.40 | 11.9 % |
| BTCUSD | HOUR_4 | KI long 55% | 1.5/4.5 | 8 | 25 % | -10.4 % | -1.303 % | 0.44 | 17.4 % |
| GOLD | HOUR | KI long 55% | 1.5/4.5 | 43 | 26 % | -10.4 % | -0.243 % | 0.60 | 15.2 % |
| GOLD | HOUR | KI long 60% | 1.5/4.5 | 33 | 21 % | -10.5 % | -0.320 % | 0.50 | 12.3 % |
| DE40 | HOUR | Immer kaufen | 1.5/2.0 | 181 | 41 % | -10.6 % | -0.058 % | 0.78 | 14.6 % |
| US500 | MINUTE_15 | KI long+short 60% | 1.5/2.0 | 165 | 39 % | -10.6 % | -0.064 % | 0.63 | 11.7 % |
| US500 | HOUR | KI long+short 55% | 1.5/2.0 | 135 | 39 % | -10.6 % | -0.079 % | 0.74 | 11.4 % |
| OIL_CRUDE | MINUTE_15 | KI long 55% | 2.0/4.0 | 151 | 43 % | -10.7 % | -0.071 % | 0.83 | 14.4 % |
| GOLD | MINUTE_15 | KI long+short 55% | 1.5/2.0 | 211 | 43 % | -10.8 % | -0.051 % | 0.75 | 11.4 % |
| DE40 | MINUTE_15 | KI long+short 60% | 2.0/4.0 | 116 | 34 % | -10.8 % | -0.093 % | 0.54 | 13.6 % |
| DE40 | MINUTE_15 | Immer kaufen | 1.5/4.5 | 333 | 34 % | -10.8 % | -0.033 % | 0.79 | 15.5 % |
| SILVER | HOUR_4 | Regel long | 2.0/4.0 | 7 | 29 % | -10.9 % | -1.560 % | 0.22 | 10.9 % |
| GOLD | HOUR_4 | KI long+short 60% | 2.0/4.0 | 17 | 24 % | -11.1 % | -0.654 % | 0.50 | 13.7 % |
| GOLD | HOUR_4 | Immer kaufen | 1.0/3.0 | 46 | 20 % | -11.1 % | -0.242 % | 0.68 | 13.1 % |
| SILVER | MINUTE_15 | KI long 60% | 1.5/4.5 | 56 | 34 % | -11.2 % | -0.201 % | 0.35 | 11.6 % |
| GOLD | HOUR_4 | KI long+short 55% | 1.5/2.0 | 43 | 37 % | -11.3 % | -0.262 % | 0.71 | 18.7 % |
| OIL_CRUDE | MINUTE_15 | KI long 60% | 1.5/4.5 | 54 | 31 % | -11.4 % | -0.211 % | 0.53 | 12.8 % |
| GOLD | HOUR_4 | Immer kaufen | 1.5/2.0 | 43 | 35 % | -11.4 % | -0.266 % | 0.71 | 13.1 % |
| EURUSD | HOUR | Immer kaufen | 1.5/2.0 | 169 | 34 % | -11.4 % | -0.068 % | 0.47 | 12.0 % |
| US500 | HOUR | Immer kaufen | 2.0/4.0 | 103 | 34 % | -11.5 % | -0.111 % | 0.73 | 15.1 % |
| GOLD | HOUR | KI long 60% | 2.0/4.0 | 40 | 32 % | -11.5 % | -0.288 % | 0.57 | 14.5 % |
| US500 | MINUTE_15 | KI long 55% | 1.5/2.0 | 160 | 36 % | -11.5 % | -0.072 % | 0.59 | 12.3 % |
| US100 | MINUTE_15 | KI long+short 60% | 1.5/4.5 | 81 | 28 % | -11.6 % | -0.143 % | 0.55 | 13.7 % |
| US100 | MINUTE_15 | KI long 60% | 1.5/2.0 | 92 | 34 % | -11.6 % | -0.126 % | 0.57 | 13.3 % |
| DE40 | HOUR_4 | KI long+short 60% | 1.5/2.0 | 37 | 27 % | -11.7 % | -0.315 % | 0.52 | 11.7 % |
| BTCUSD | HOUR_4 | KI long 55% | 1.5/2.0 | 23 | 30 % | -11.7 % | -0.509 % | 0.67 | 26.5 % |
| DE40 | MINUTE_15 | Immer kaufen | 1.5/2.0 | 440 | 45 % | -11.8 % | -0.027 % | 0.80 | 14.7 % |
| BTCUSD | MINUTE_15 | KI long+short 60% | 1.5/2.0 | 136 | 40 % | -12.1 % | -0.089 % | 0.77 | 15.2 % |
| GOLD | MINUTE_15 | KI long+short 60% | 1.5/2.0 | 140 | 41 % | -12.2 % | -0.087 % | 0.61 | 13.8 % |
| EURUSD | HOUR | Immer kaufen | 1.0/3.0 | 189 | 19 % | -12.3 % | -0.065 % | 0.44 | 12.8 % |
| US100 | HOUR_4 | Immer kaufen | 2.0/4.0 | 25 | 28 % | -12.4 % | -0.496 % | 0.62 | 19.8 % |
| BTCUSD | MINUTE_15 | KI long 60% | 2.0/4.0 | 77 | 35 % | -12.4 % | -0.162 % | 0.65 | 18.4 % |
| BTCUSD | HOUR_4 | Regel long | 1.5/2.0 | 12 | 25 % | -12.5 % | -1.038 % | 0.43 | 15.7 % |
| SILVER | HOUR | KI long+short 60% | 1.5/4.5 | 45 | 31 % | -12.6 % | -0.279 % | 0.68 | 22.0 % |
| US500 | HOUR | Immer kaufen | 1.5/2.0 | 161 | 39 % | -12.6 % | -0.079 % | 0.73 | 14.9 % |
| DE40 | MINUTE_15 | Immer kaufen | 1.0/3.0 | 447 | 30 % | -12.7 % | -0.028 % | 0.77 | 14.0 % |
| US500 | HOUR | Immer kaufen | 1.0/3.0 | 176 | 23 % | -12.9 % | -0.074 % | 0.72 | 16.7 % |
| US500 | HOUR | KI long+short 60% | 1.5/2.0 | 125 | 37 % | -13.0 % | -0.104 % | 0.67 | 13.0 % |
| US500 | HOUR | KI long 55% | 1.5/2.0 | 111 | 37 % | -13.0 % | -0.117 % | 0.66 | 14.8 % |
| US100 | HOUR | KI long+short 55% | 2.0/4.0 | 78 | 35 % | -13.0 % | -0.167 % | 0.77 | 21.3 % |
| EURUSD | MINUTE_15 | Immer kaufen | 2.0/4.0 | 296 | 32 % | -13.1 % | -0.044 % | 0.43 | 13.6 % |
| GOLD | HOUR_4 | KI long 60% | 1.5/4.5 | 13 | 8 % | -13.3 % | -1.021 % | 0.04 | 13.3 % |
| SILVER | MINUTE_15 | KI long+short 60% | 2.0/4.0 | 142 | 42 % | -13.3 % | -0.094 % | 0.76 | 21.4 % |
| OIL_CRUDE | HOUR_4 | Immer kaufen | 2.0/4.0 | 23 | 30 % | -13.4 % | -0.583 % | 0.70 | 27.0 % |
| GOLD | HOUR | KI long 60% | 1.5/2.0 | 50 | 32 % | -13.4 % | -0.269 % | 0.51 | 15.4 % |
| DE40 | MINUTE_15 | KI long+short 55% | 2.0/4.0 | 160 | 36 % | -13.6 % | -0.085 % | 0.57 | 15.7 % |
| OIL_CRUDE | MINUTE_15 | KI long+short 55% | 1.5/4.5 | 99 | 32 % | -13.6 % | -0.138 % | 0.67 | 14.4 % |
| SILVER | MINUTE_15 | KI long 55% | 1.5/4.5 | 78 | 31 % | -13.7 % | -0.176 % | 0.50 | 16.5 % |
| OIL_CRUDE | MINUTE_15 | KI long+short 60% | 2.0/4.0 | 106 | 41 % | -13.7 % | -0.130 % | 0.72 | 13.7 % |
| DE40 | MINUTE_15 | KI long+short 55% | 1.5/2.0 | 244 | 39 % | -13.8 % | -0.057 % | 0.63 | 15.1 % |
| OIL_CRUDE | HOUR | KI long 60% | 2.0/4.0 | 51 | 33 % | -13.9 % | -0.272 % | 0.71 | 27.3 % |
| GOLD | MINUTE_15 | KI long+short 55% | 2.0/4.0 | 159 | 42 % | -13.9 % | -0.088 % | 0.65 | 17.9 % |
| BTCUSD | MINUTE_15 | Regel long | 1.5/4.5 | 65 | 28 % | -14.0 % | -0.215 % | 0.50 | 16.7 % |
| GOLD | HOUR_4 | KI long+short 55% | 1.5/4.5 | 22 | 18 % | -14.2 % | -0.646 % | 0.40 | 14.2 % |
| BTCUSD | HOUR | KI long 55% | 2.0/4.0 | 48 | 31 % | -14.2 % | -0.296 % | 0.69 | 24.1 % |
| US500 | MINUTE_15 | KI long+short 55% | 1.5/2.0 | 260 | 36 % | -14.3 % | -0.055 % | 0.64 | 16.0 % |
| OIL_CRUDE | HOUR | KI long 55% | 1.5/2.0 | 109 | 39 % | -14.4 % | -0.132 % | 0.81 | 23.7 % |
| OIL_CRUDE | MINUTE_15 | Immer kaufen | 2.0/4.0 | 300 | 42 % | -14.5 % | -0.048 % | 0.88 | 24.8 % |
| OIL_CRUDE | HOUR | Immer kaufen | 2.0/4.0 | 97 | 35 % | -14.6 % | -0.150 % | 0.84 | 29.1 % |
| OIL_CRUDE | HOUR | KI long 55% | 1.0/3.0 | 34 | 15 % | -14.6 % | -0.430 % | 0.37 | 14.6 % |
| GOLD | HOUR_4 | Immer kaufen | 1.5/4.5 | 28 | 21 % | -14.7 % | -0.524 % | 0.53 | 14.7 % |
| BTCUSD | MINUTE_15 | Regel long | 1.5/2.0 | 65 | 31 % | -14.9 % | -0.229 % | 0.46 | 15.2 % |
| SILVER | MINUTE_15 | KI long 60% | 2.0/4.0 | 70 | 34 % | -15.0 % | -0.214 % | 0.43 | 16.5 % |
| US100 | HOUR | KI long+short 55% | 1.5/2.0 | 129 | 40 % | -15.1 % | -0.117 % | 0.76 | 16.8 % |
| SILVER | HOUR_4 | KI long 55% | 1.5/2.0 | 35 | 34 % | -15.3 % | -0.436 % | 0.73 | 21.7 % |
| GOLD | HOUR | KI long 55% | 1.5/2.0 | 64 | 33 % | -15.3 % | -0.239 % | 0.55 | 17.5 % |
| US100 | MINUTE_15 | KI long 55% | 2.0/4.0 | 113 | 37 % | -15.4 % | -0.136 % | 0.60 | 20.6 % |
| OIL_CRUDE | MINUTE_15 | KI long+short 60% | 1.5/4.5 | 66 | 33 % | -15.4 % | -0.234 % | 0.48 | 16.5 % |
| US100 | HOUR | KI long+short 60% | 1.5/2.0 | 113 | 37 % | -15.6 % | -0.138 % | 0.73 | 16.2 % |
| SILVER | HOUR_4 | Regel long | 1.0/3.0 | 10 | 0 % | -15.8 % | -1.579 % | 0.00 | 15.8 % |
| US100 | MINUTE_15 | KI long+short 60% | 1.5/2.0 | 154 | 35 % | -15.8 % | -0.103 % | 0.61 | 16.0 % |
| US100 | MINUTE_15 | KI long 55% | 1.5/2.0 | 126 | 36 % | -15.8 % | -0.125 % | 0.55 | 18.3 % |
| GOLD | HOUR_4 | KI long+short 60% | 1.5/4.5 | 17 | 12 % | -16.0 % | -0.942 % | 0.14 | 16.9 % |
| US500 | MINUTE_15 | Immer kaufen | 1.0/3.0 | 489 | 28 % | -16.1 % | -0.033 % | 0.72 | 18.8 % |
| US500 | MINUTE_15 | Immer kaufen | 1.5/4.5 | 356 | 31 % | -16.1 % | -0.045 % | 0.70 | 19.0 % |
| OIL_CRUDE | HOUR | KI long 60% | 1.5/4.5 | 36 | 19 % | -16.2 % | -0.451 % | 0.47 | 17.4 % |
| BTCUSD | HOUR | KI long 55% | 1.5/4.5 | 22 | 18 % | -16.3 % | -0.741 % | 0.24 | 19.4 % |
| EURUSD | MINUTE_15 | Immer kaufen | 1.5/4.5 | 344 | 26 % | -16.3 % | -0.047 % | 0.38 | 16.7 % |
| GOLD | HOUR_4 | Immer kaufen | 2.0/4.0 | 23 | 26 % | -16.4 % | -0.714 % | 0.43 | 16.8 % |
| BTCUSD | MINUTE_15 | KI long+short 55% | 2.0/4.0 | 163 | 40 % | -16.6 % | -0.102 % | 0.76 | 23.8 % |
| US500 | MINUTE_15 | Immer kaufen | 2.0/4.0 | 318 | 36 % | -16.6 % | -0.052 % | 0.69 | 20.0 % |
| US100 | HOUR | Immer kaufen | 1.5/4.5 | 120 | 28 % | -16.8 % | -0.140 % | 0.75 | 20.6 % |
| OIL_CRUDE | HOUR | KI long 60% | 1.5/2.0 | 84 | 37 % | -17.2 % | -0.204 % | 0.72 | 21.3 % |
| SILVER | MINUTE_15 | KI long 55% | 1.5/2.0 | 133 | 34 % | -17.2 % | -0.129 % | 0.63 | 19.7 % |
| OIL_CRUDE | MINUTE_15 | Immer kaufen | 1.0/3.0 | 472 | 29 % | -17.3 % | -0.037 % | 0.87 | 26.7 % |
| SILVER | MINUTE_15 | KI long 55% | 2.0/4.0 | 99 | 30 % | -17.3 % | -0.175 % | 0.53 | 22.6 % |
| US100 | MINUTE_15 | KI long+short 55% | 2.0/4.0 | 158 | 35 % | -17.8 % | -0.113 % | 0.64 | 22.7 % |
| OIL_CRUDE | HOUR | Immer kaufen | 1.5/4.5 | 111 | 30 % | -18.0 % | -0.162 % | 0.80 | 33.0 % |
| BTCUSD | MINUTE_15 | Regel long | 2.0/4.0 | 62 | 29 % | -18.3 % | -0.295 % | 0.44 | 20.1 % |
| OIL_CRUDE | MINUTE_15 | Immer kaufen | 1.5/4.5 | 348 | 36 % | -18.3 % | -0.053 % | 0.86 | 28.9 % |
| BTCUSD | HOUR | KI long 60% | 1.5/2.0 | 37 | 30 % | -18.4 % | -0.497 % | 0.42 | 19.9 % |
| EURUSD | MINUTE_15 | Immer kaufen | 1.5/2.0 | 446 | 35 % | -18.4 % | -0.041 % | 0.40 | 18.5 % |
| BTCUSD | MINUTE_15 | KI long+short 55% | 1.5/2.0 | 214 | 39 % | -18.5 % | -0.087 % | 0.76 | 26.6 % |
| US100 | HOUR | KI long 60% | 2.0/4.0 | 48 | 29 % | -18.8 % | -0.392 % | 0.55 | 21.7 % |
| EURUSD | MINUTE_15 | Immer kaufen | 1.0/3.0 | 475 | 24 % | -19.0 % | -0.040 % | 0.38 | 19.2 % |
| US100 | HOUR | Immer kaufen | 1.0/3.0 | 186 | 22 % | -19.4 % | -0.104 % | 0.75 | 23.5 % |
| US100 | MINUTE_15 | KI long+short 55% | 1.5/2.0 | 250 | 39 % | -19.4 % | -0.078 % | 0.66 | 20.1 % |
| BTCUSD | HOUR_4 | Regel long | 1.0/3.0 | 12 | 0 % | -19.5 % | -1.624 % | 0.00 | 19.5 % |
| SILVER | HOUR | KI long 60% | 1.5/4.5 | 28 | 21 % | -19.6 % | -0.699 % | 0.34 | 26.4 % |
| SILVER | HOUR | KI long 60% | 1.5/2.0 | 57 | 32 % | -19.7 % | -0.345 % | 0.60 | 26.8 % |
| US100 | HOUR | Immer kaufen | 2.0/4.0 | 103 | 33 % | -20.0 % | -0.194 % | 0.71 | 25.1 % |
| SILVER | HOUR_4 | KI long 60% | 1.5/2.0 | 30 | 30 % | -20.1 % | -0.672 % | 0.62 | 23.6 % |
| US100 | MINUTE_15 | Immer kaufen | 1.5/4.5 | 348 | 32 % | -20.4 % | -0.059 % | 0.75 | 26.4 % |
| US500 | MINUTE_15 | Immer kaufen | 1.5/2.0 | 479 | 41 % | -20.8 % | -0.043 % | 0.68 | 21.9 % |
| BTCUSD | HOUR | KI long 60% | 2.0/4.0 | 30 | 23 % | -21.0 % | -0.700 % | 0.32 | 25.9 % |
| OIL_CRUDE | MINUTE_15 | Immer kaufen | 1.5/2.0 | 460 | 43 % | -21.7 % | -0.047 % | 0.86 | 30.1 % |
| OIL_CRUDE | HOUR | KI long 55% | 1.5/4.5 | 52 | 21 % | -22.0 % | -0.422 % | 0.50 | 24.7 % |
| GOLD | MINUTE_15 | Immer kaufen | 2.0/4.0 | 288 | 34 % | -22.0 % | -0.076 % | 0.67 | 22.6 % |
| BTCUSD | MINUTE_15 | KI long 55% | 1.5/2.0 | 133 | 33 % | -22.0 % | -0.166 % | 0.59 | 27.4 % |
| US100 | HOUR | Immer kaufen | 1.5/2.0 | 158 | 37 % | -22.5 % | -0.142 % | 0.70 | 25.4 % |
| US100 | MINUTE_15 | Immer kaufen | 2.0/4.0 | 308 | 37 % | -22.5 % | -0.073 % | 0.71 | 28.8 % |
| BTCUSD | MINUTE_15 | KI long 55% | 2.0/4.0 | 111 | 33 % | -22.6 % | -0.203 % | 0.58 | 27.2 % |
| OIL_CRUDE | HOUR | KI long+short 55% | 1.0/3.0 | 44 | 11 % | -22.7 % | -0.516 % | 0.28 | 22.7 % |
| SILVER | HOUR | KI long 55% | 1.5/4.5 | 40 | 20 % | -22.9 % | -0.571 % | 0.47 | 26.0 % |
| GOLD | HOUR | Immer kaufen | 1.0/3.0 | 179 | 21 % | -23.0 % | -0.129 % | 0.66 | 24.3 % |
| BTCUSD | HOUR_4 | Regel long | 2.0/4.0 | 10 | 10 % | -23.5 % | -2.350 % | 0.10 | 26.0 % |
| BTCUSD | MINUTE_15 | KI long 60% | 1.5/2.0 | 85 | 27 % | -23.8 % | -0.280 % | 0.38 | 24.1 % |
| SILVER | HOUR | KI long 55% | 1.5/2.0 | 82 | 33 % | -23.9 % | -0.291 % | 0.65 | 32.1 % |
| OIL_CRUDE | HOUR | KI long+short 60% | 1.5/4.5 | 50 | 18 % | -23.9 % | -0.479 % | 0.47 | 23.9 % |
| GOLD | HOUR | Immer kaufen | 2.0/4.0 | 104 | 31 % | -24.0 % | -0.231 % | 0.62 | 26.4 % |
| SILVER | HOUR | KI long 55% | 2.0/4.0 | 49 | 33 % | -25.1 % | -0.511 % | 0.59 | 28.1 % |
| BTCUSD | HOUR_4 | Regel long+short | 2.0/4.0 | 16 | 25 % | -25.5 % | -1.594 % | 0.23 | 29.3 % |
| US100 | HOUR | KI long 55% | 2.0/4.0 | 59 | 27 % | -25.5 % | -0.433 % | 0.49 | 26.9 % |
| GOLD | MINUTE_15 | Immer kaufen | 1.5/4.5 | 327 | 30 % | -26.1 % | -0.080 % | 0.64 | 27.0 % |
| SILVER | HOUR | KI long 60% | 2.0/4.0 | 38 | 26 % | -26.3 % | -0.692 % | 0.46 | 29.7 % |
| SILVER | HOUR | KI long+short 55% | 1.5/4.5 | 62 | 27 % | -26.4 % | -0.426 % | 0.55 | 36.5 % |
| BTCUSD | HOUR_4 | Regel long | 1.5/4.5 | 11 | 0 % | -26.6 % | -2.414 % | 0.00 | 26.6 % |
| OIL_CRUDE | MINUTE_15 | KI long+short 55% | 2.0/4.0 | 170 | 38 % | -27.1 % | -0.159 % | 0.66 | 27.3 % |
| OIL_CRUDE | HOUR | KI long+short 60% | 1.5/2.0 | 114 | 35 % | -27.5 % | -0.241 % | 0.67 | 28.7 % |
| GOLD | HOUR | Immer kaufen | 1.5/4.5 | 129 | 22 % | -27.7 % | -0.214 % | 0.59 | 28.6 % |
| BTCUSD | HOUR | KI long 55% | 1.5/2.0 | 57 | 28 % | -27.7 % | -0.486 % | 0.43 | 28.6 % |
| US100 | MINUTE_15 | Immer kaufen | 1.0/3.0 | 477 | 26 % | -27.7 % | -0.058 % | 0.68 | 31.7 % |
| US100 | MINUTE_15 | Immer kaufen | 1.5/2.0 | 438 | 39 % | -28.6 % | -0.065 % | 0.69 | 30.7 % |
| GOLD | MINUTE_15 | Immer kaufen | 1.0/3.0 | 431 | 24 % | -29.3 % | -0.068 % | 0.62 | 30.0 % |
| OIL_CRUDE | HOUR | KI long+short 55% | 1.5/2.0 | 142 | 36 % | -29.5 % | -0.208 % | 0.72 | 33.9 % |
| SILVER | HOUR_4 | KI long 60% | 1.5/4.5 | 18 | 6 % | -29.6 % | -1.647 % | 0.24 | 35.2 % |
| SILVER | HOUR_4 | Immer kaufen | 1.5/4.5 | 31 | 19 % | -29.9 % | -0.964 % | 0.52 | 41.3 % |
| SILVER | HOUR_4 | KI long 60% | 2.0/4.0 | 18 | 17 % | -29.9 % | -1.661 % | 0.40 | 29.9 % |
| SILVER | HOUR_4 | KI long 55% | 2.0/4.0 | 21 | 24 % | -30.2 % | -1.440 % | 0.39 | 30.6 % |
| SILVER | HOUR_4 | Immer kaufen | 2.0/4.0 | 24 | 21 % | -31.5 % | -1.311 % | 0.45 | 37.2 % |
| SILVER | HOUR_4 | KI long+short 60% | 1.5/4.5 | 21 | 10 % | -31.6 % | -1.504 % | 0.29 | 35.2 % |
| GOLD | MINUTE_15 | Immer kaufen | 1.5/2.0 | 387 | 35 % | -31.9 % | -0.082 % | 0.60 | 32.6 % |
| GOLD | HOUR | Immer kaufen | 1.5/2.0 | 174 | 32 % | -31.9 % | -0.184 % | 0.61 | 32.8 % |
| SILVER | HOUR_4 | Immer kaufen | 1.5/2.0 | 48 | 31 % | -31.9 % | -0.666 % | 0.62 | 33.9 % |
| SILVER | HOUR_4 | KI long+short 55% | 1.5/4.5 | 27 | 15 % | -32.0 % | -1.185 % | 0.43 | 33.9 % |
| SILVER | HOUR_4 | KI long 55% | 1.5/4.5 | 21 | 10 % | -32.1 % | -1.529 % | 0.28 | 37.6 % |
| OIL_CRUDE | HOUR | KI long+short 55% | 1.5/4.5 | 66 | 20 % | -33.8 % | -0.512 % | 0.41 | 36.6 % |
| SILVER | MINUTE_15 | Immer kaufen | 1.0/3.0 | 423 | 28 % | -33.8 % | -0.080 % | 0.74 | 36.9 % |
| SILVER | HOUR_4 | KI long+short 60% | 2.0/4.0 | 21 | 19 % | -34.9 % | -1.661 % | 0.39 | 34.9 % |
| OIL_CRUDE | HOUR | KI long+short 55% | 2.0/4.0 | 85 | 32 % | -35.4 % | -0.417 % | 0.60 | 40.6 % |
| BTCUSD | HOUR_4 | Immer kaufen | 1.5/2.0 | 52 | 29 % | -36.1 % | -0.694 % | 0.58 | 56.3 % |
| SILVER | MINUTE_15 | Immer kaufen | 2.0/4.0 | 273 | 36 % | -36.5 % | -0.134 % | 0.67 | 41.7 % |
| BTCUSD | MINUTE_15 | Immer kaufen | 1.5/2.0 | 433 | 39 % | -36.9 % | -0.085 % | 0.76 | 46.2 % |
| SILVER | HOUR | Immer kaufen | 1.5/2.0 | 170 | 35 % | -37.2 % | -0.219 % | 0.74 | 49.9 % |
| SILVER | HOUR_4 | KI long+short 55% | 2.0/4.0 | 23 | 22 % | -37.7 % | -1.637 % | 0.34 | 37.7 % |
| SILVER | HOUR | Immer kaufen | 1.0/3.0 | 186 | 21 % | -38.7 % | -0.208 % | 0.71 | 49.4 % |
| SILVER | MINUTE_15 | Immer kaufen | 1.5/4.5 | 313 | 32 % | -38.8 % | -0.124 % | 0.66 | 43.0 % |
| SILVER | MINUTE_15 | Immer kaufen | 1.5/2.0 | 373 | 39 % | -41.3 % | -0.111 % | 0.68 | 42.6 % |
| SILVER | HOUR | Immer kaufen | 1.5/4.5 | 125 | 25 % | -41.6 % | -0.333 % | 0.65 | 47.6 % |
| BTCUSD | HOUR_4 | Immer kaufen | 1.5/4.5 | 42 | 21 % | -42.5 % | -1.012 % | 0.45 | 61.6 % |
| BTCUSD | HOUR_4 | Immer kaufen | 1.0/3.0 | 57 | 16 % | -43.2 % | -0.758 % | 0.48 | 64.4 % |
| BTCUSD | HOUR | Immer kaufen | 1.0/3.0 | 198 | 23 % | -45.5 % | -0.230 % | 0.66 | 57.2 % |
| OIL_CRUDE | HOUR | KI long+short 60% | 2.0/4.0 | 73 | 25 % | -45.6 % | -0.625 % | 0.45 | 50.8 % |
| BTCUSD | MINUTE_15 | Immer kaufen | 2.0/4.0 | 310 | 35 % | -46.7 % | -0.150 % | 0.66 | 53.4 % |
| BTCUSD | HOUR_4 | Immer kaufen | 2.0/4.0 | 33 | 24 % | -47.3 % | -1.434 % | 0.41 | 63.8 % |
| SILVER | HOUR | Immer kaufen | 2.0/4.0 | 109 | 29 % | -48.9 % | -0.448 % | 0.61 | 52.3 % |
| BTCUSD | MINUTE_15 | Immer kaufen | 1.5/4.5 | 354 | 31 % | -49.9 % | -0.141 % | 0.65 | 57.8 % |
| BTCUSD | MINUTE_15 | Immer kaufen | 1.0/3.0 | 478 | 26 % | -52.8 % | -0.110 % | 0.65 | 59.0 % |
| BTCUSD | HOUR | Immer kaufen | 1.5/2.0 | 190 | 35 % | -56.1 % | -0.295 % | 0.65 | 67.9 % |
| BTCUSD | HOUR | Immer kaufen | 1.5/4.5 | 140 | 24 % | -56.4 % | -0.403 % | 0.57 | 65.0 % |
| BTCUSD | HOUR | Immer kaufen | 2.0/4.0 | 122 | 30 % | -57.6 % | -0.472 % | 0.56 | 67.0 % |

</details>