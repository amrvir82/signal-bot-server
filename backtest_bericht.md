# Backtest-Bericht
Getestet: 768 Varianten, davon 513 mit mind. 30 Trades. **121 davon im Plus** (nach Spread 0.03 % und 0.02 % pro Nacht).

Prozente = Summe der Kursbewegungen pro Trade, nicht dein Kontostand. Testzeitraum: die letzten 90 Tage. Die KI kennt diese Daten beim Testen nicht.

> **Achtung:** Bei so vielen Varianten sieht die beste oft nur durch Zufall gut aus. Eine Gewinner-Variante muss sich erst im Demokonto bestaetigen.

## Ueberblick pro Markt
| Markt | Varianten im Plus | beste Variante | Ergebnis |
|---|---|---|---|
| GOLD | 11 von 67 | HOUR KI long+short 60% 2.0/4.0 | +16.1 % (76 Trades) |
| SILVER | 11 von 67 | HOUR KI long+short 55% 1.5/2.0 | +20.0 % (127 Trades) |
| US500 | 17 von 64 | HOUR Regel long+short 1.5/4.5 | +7.2 % (42 Trades) |
| US100 | 16 von 66 | HOUR_4 KI long+short 60% 1.5/2.0 | +16.4 % (36 Trades) |
| DE40 | 23 von 58 | HOUR KI long+short 60% 1.5/2.0 | +8.5 % (108 Trades) |
| OIL_CRUDE | 16 von 66 | MINUTE_15 KI long 60% 1.5/2.0 | +8.1 % (148 Trades) |
| EURUSD | 7 von 63 | HOUR KI long+short 55% 1.0/3.0 | +1.8 % (62 Trades) |
| BTCUSD | 20 von 62 | HOUR_4 KI long+short 55% 1.5/2.0 | +15.7 % (30 Trades) |

## Top 15
| Markt | Zeitrahmen | Strategie | Stop/Ziel | Trades | Gewinner | Summe | pro Trade | Profitfaktor | groesster Rueckgang |
|---|---|---|---|---|---|---|---|---|---|
| SILVER | HOUR | KI long+short 55% | 1.5/2.0 | 127 | 49 % | +20.0 % | +0.158 % | 1.24 | 13.3 % |
| SILVER | HOUR | KI long+short 60% | 1.5/2.0 | 101 | 49 % | +16.9 % | +0.168 % | 1.26 | 16.0 % |
| US100 | HOUR_4 | KI long+short 60% | 1.5/2.0 | 36 | 56 % | +16.4 % | +0.457 % | 1.67 | 7.0 % |
| GOLD | HOUR | KI long+short 60% | 2.0/4.0 | 76 | 50 % | +16.1 % | +0.212 % | 1.48 | 5.4 % |
| BTCUSD | HOUR_4 | KI long+short 55% | 1.5/2.0 | 30 | 53 % | +15.7 % | +0.523 % | 1.42 | 15.0 % |
| GOLD | HOUR | KI long+short 55% | 2.0/4.0 | 77 | 49 % | +15.2 % | +0.198 % | 1.47 | 6.2 % |
| BTCUSD | MINUTE_15 | Regel short | 2.0/4.0 | 65 | 55 % | +15.0 % | +0.231 % | 1.89 | 2.9 % |
| BTCUSD | HOUR | KI long+short 55% | 2.0/4.0 | 80 | 48 % | +14.2 % | +0.178 % | 1.23 | 11.4 % |
| SILVER | HOUR | KI long+short 55% | 2.0/4.0 | 80 | 41 % | +13.1 % | +0.164 % | 1.19 | 20.5 % |
| US100 | HOUR_4 | KI long+short 55% | 1.5/2.0 | 41 | 51 % | +13.0 % | +0.318 % | 1.45 | 8.3 % |
| BTCUSD | HOUR_4 | KI long+short 60% | 1.5/2.0 | 32 | 50 % | +11.9 % | +0.372 % | 1.29 | 15.0 % |
| BTCUSD | MINUTE_15 | Regel short | 1.5/4.5 | 69 | 48 % | +11.5 % | +0.167 % | 1.63 | 4.2 % |
| US100 | HOUR | Regel short | 1.5/4.5 | 32 | 47 % | +11.3 % | +0.353 % | 1.91 | 3.6 % |
| BTCUSD | HOUR | KI long+short 55% | 1.0/3.0 | 44 | 32 % | +10.8 % | +0.245 % | 1.38 | 8.4 % |
| BTCUSD | MINUTE_15 | Regel short | 1.5/2.0 | 69 | 57 % | +10.6 % | +0.154 % | 1.64 | 3.8 % |

## Zum Vergleich: einfach kaufen und halten
| Markt | Zeitrahmen | Testzeitraum | Ergebnis |
|---|---|---|---|
| GOLD | MINUTE_15 | 23.09.26-22.12.26 | -15.9 % |
| GOLD | HOUR | 23.09.26-22.12.26 | -15.9 % |
| GOLD | HOUR_4 | 23.09.26-22.12.26 | -15.9 % |
| SILVER | MINUTE_15 | 23.09.26-22.12.26 | -35.7 % |
| SILVER | HOUR | 23.09.26-22.12.26 | -35.6 % |
| SILVER | HOUR_4 | 23.09.26-22.12.26 | -35.5 % |
| US500 | MINUTE_15 | 23.09.26-22.12.26 | -5.3 % |
| US500 | HOUR | 23.09.26-22.12.26 | -5.1 % |
| US500 | HOUR_4 | 23.09.26-22.12.26 | -5.2 % |
| US100 | MINUTE_15 | 23.09.26-22.12.26 | -9.9 % |
| US100 | HOUR | 23.09.26-22.12.26 | -9.7 % |
| US100 | HOUR_4 | 23.09.26-22.12.26 | -10.0 % |
| DE40 | MINUTE_15 | 23.09.26-22.12.26 | +2.4 % |
| DE40 | HOUR | 23.09.26-22.12.26 | +2.8 % |
| DE40 | HOUR_4 | 23.09.26-22.12.26 | +2.5 % |
| OIL_CRUDE | MINUTE_15 | 23.09.26-22.12.26 | -8.4 % |
| OIL_CRUDE | HOUR | 23.09.26-22.12.26 | -7.3 % |
| OIL_CRUDE | HOUR_4 | 23.09.26-22.12.26 | -8.5 % |
| EURUSD | MINUTE_15 | 23.09.26-22.12.26 | -6.1 % |
| EURUSD | HOUR | 23.09.26-22.12.26 | -5.9 % |
| EURUSD | HOUR_4 | 23.09.26-22.12.26 | -6.0 % |
| BTCUSD | MINUTE_15 | 23.09.26-22.12.26 | -46.0 % |
| BTCUSD | HOUR | 23.09.26-22.12.26 | -45.9 % |
| BTCUSD | HOUR_4 | 23.09.26-22.12.26 | -46.1 % |

## Schlechteste 5
| Markt | Zeitrahmen | Strategie | Stop/Ziel | Trades | Gewinner | Summe | pro Trade | Profitfaktor | groesster Rueckgang |
|---|---|---|---|---|---|---|---|---|---|
| BTCUSD | HOUR_4 | Immer kaufen | 2.0/4.0 | 31 | 19 % | -59.3 % | -1.912 % | 0.25 | 63.8 % |
| BTCUSD | HOUR | Immer kaufen | 2.0/4.0 | 120 | 30 % | -59.3 % | -0.495 % | 0.52 | 67.7 % |
| BTCUSD | HOUR | Immer kaufen | 1.5/2.0 | 187 | 34 % | -60.3 % | -0.322 % | 0.61 | 68.2 % |
| BTCUSD | HOUR_4 | Immer kaufen | 1.0/3.0 | 58 | 14 % | -61.0 % | -1.053 % | 0.29 | 64.1 % |
| BTCUSD | HOUR | Immer kaufen | 1.5/4.5 | 140 | 23 % | -63.5 % | -0.454 % | 0.50 | 66.9 % |

<details><summary>Alle Varianten</summary>

| Markt | Zeitrahmen | Strategie | Stop/Ziel | Trades | Gewinner | Summe | pro Trade | Profitfaktor | groesster Rueckgang |
|---|---|---|---|---|---|---|---|---|---|
| BTCUSD | HOUR_4 | KI long+short 55% | 1.5/4.5 | 19 | 63 % | +42.9 % | +2.260 % | 3.37 | 10.8 % |
| BTCUSD | HOUR_4 | KI long+short 60% | 1.5/4.5 | 13 | 69 % | +32.3 % | +2.483 % | 3.13 | 10.8 % |
| BTCUSD | HOUR_4 | KI long+short 55% | 2.0/4.0 | 22 | 50 % | +26.8 % | +1.217 % | 2.14 | 8.5 % |
| BTCUSD | HOUR_4 | KI long+short 60% | 2.0/4.0 | 19 | 53 % | +24.7 % | +1.299 % | 2.22 | 8.5 % |
| SILVER | HOUR | KI long+short 55% | 1.5/2.0 | 127 | 49 % | +20.0 % | +0.158 % | 1.24 | 13.3 % |
| BTCUSD | HOUR_4 | Regel short | 1.5/2.0 | 12 | 75 % | +19.8 % | +1.649 % | 5.01 | 1.9 % |
| SILVER | HOUR_4 | Regel short | 1.0/3.0 | 8 | 75 % | +18.3 % | +2.290 % | 6.53 | 1.7 % |
| SILVER | HOUR_4 | Regel short | 1.5/4.5 | 6 | 83 % | +17.7 % | +2.953 % | 8.63 | 2.3 % |
| BTCUSD | HOUR_4 | KI long+short 55% | 1.0/3.0 | 13 | 46 % | +17.7 % | +1.361 % | 2.14 | 7.5 % |
| BTCUSD | HOUR | Regel short | 2.0/4.0 | 29 | 52 % | +17.3 % | +0.595 % | 2.11 | 4.3 % |
| SILVER | HOUR | KI long+short 60% | 1.5/2.0 | 101 | 49 % | +16.9 % | +0.168 % | 1.26 | 16.0 % |
| US100 | HOUR_4 | KI long+short 60% | 1.5/2.0 | 36 | 56 % | +16.4 % | +0.457 % | 1.67 | 7.0 % |
| BTCUSD | HOUR_4 | Regel short | 2.0/4.0 | 12 | 67 % | +16.3 % | +1.358 % | 3.69 | 5.3 % |
| GOLD | HOUR | KI long+short 60% | 2.0/4.0 | 76 | 50 % | +16.1 % | +0.212 % | 1.48 | 5.4 % |
| SILVER | HOUR_4 | Regel short | 1.5/2.0 | 7 | 86 % | +15.9 % | +2.276 % | 7.86 | 2.3 % |
| BTCUSD | HOUR_4 | KI long+short 55% | 1.5/2.0 | 30 | 53 % | +15.7 % | +0.523 % | 1.42 | 15.0 % |
| BTCUSD | HOUR_4 | Regel short | 1.5/4.5 | 12 | 58 % | +15.3 % | +1.277 % | 2.93 | 5.3 % |
| GOLD | HOUR | KI long+short 55% | 2.0/4.0 | 77 | 49 % | +15.2 % | +0.198 % | 1.47 | 6.2 % |
| SILVER | HOUR_4 | Regel short | 2.0/4.0 | 6 | 83 % | +15.1 % | +2.514 % | 5.89 | 3.1 % |
| BTCUSD | MINUTE_15 | Regel short | 2.0/4.0 | 65 | 55 % | +15.0 % | +0.231 % | 1.89 | 2.9 % |
| BTCUSD | HOUR | KI long+short 55% | 2.0/4.0 | 80 | 48 % | +14.2 % | +0.178 % | 1.23 | 11.4 % |
| SILVER | HOUR | KI long+short 55% | 2.0/4.0 | 80 | 41 % | +13.1 % | +0.164 % | 1.19 | 20.5 % |
| US100 | HOUR_4 | KI long+short 55% | 1.5/2.0 | 41 | 51 % | +13.0 % | +0.318 % | 1.45 | 8.3 % |
| US100 | HOUR_4 | Regel short | 2.0/4.0 | 6 | 67 % | +12.6 % | +2.096 % | 6.57 | 1.2 % |
| BTCUSD | HOUR_4 | KI long+short 60% | 1.0/3.0 | 9 | 44 % | +11.9 % | +1.328 % | 1.96 | 6.9 % |
| BTCUSD | HOUR_4 | KI long+short 60% | 1.5/2.0 | 32 | 50 % | +11.9 % | +0.372 % | 1.29 | 15.0 % |
| OIL_CRUDE | HOUR_4 | Regel long+short | 2.0/4.0 | 9 | 67 % | +11.6 % | +1.289 % | 2.13 | 3.8 % |
| BTCUSD | MINUTE_15 | Regel short | 1.5/4.5 | 69 | 48 % | +11.5 % | +0.167 % | 1.63 | 4.2 % |
| US100 | HOUR | Regel short | 1.5/4.5 | 32 | 47 % | +11.3 % | +0.353 % | 1.91 | 3.6 % |
| BTCUSD | HOUR | KI long+short 55% | 1.0/3.0 | 44 | 32 % | +10.8 % | +0.245 % | 1.38 | 8.4 % |
| BTCUSD | MINUTE_15 | Regel short | 1.5/2.0 | 69 | 57 % | +10.6 % | +0.154 % | 1.64 | 3.8 % |
| US100 | HOUR_4 | Regel short | 1.0/3.0 | 6 | 67 % | +10.5 % | +1.751 % | 9.44 | 1.2 % |
| SILVER | HOUR_4 | Regel long+short | 1.5/2.0 | 10 | 60 % | +10.2 % | +1.023 % | 2.22 | 4.0 % |
| OIL_CRUDE | HOUR_4 | Regel short | 1.0/3.0 | 7 | 57 % | +10.0 % | +1.434 % | 2.97 | 2.1 % |
| OIL_CRUDE | HOUR_4 | Regel short | 2.0/4.0 | 6 | 67 % | +9.8 % | +1.632 % | 2.66 | 3.0 % |
| US500 | HOUR_4 | KI long+short 55% | 1.5/4.5 | 18 | 44 % | +9.4 % | +0.524 % | 1.83 | 4.2 % |
| BTCUSD | HOUR | KI long+short 60% | 1.5/2.0 | 100 | 45 % | +9.3 % | +0.093 % | 1.15 | 15.6 % |
| US100 | HOUR | Regel short | 1.0/3.0 | 33 | 42 % | +9.2 % | +0.280 % | 1.98 | 3.7 % |
| US100 | HOUR_4 | Regel short | 1.5/4.5 | 6 | 50 % | +8.9 % | +1.477 % | 4.06 | 2.9 % |
| OIL_CRUDE | HOUR_4 | Regel short | 1.5/4.5 | 7 | 57 % | +8.5 % | +1.218 % | 2.13 | 3.1 % |
| DE40 | HOUR | KI long+short 60% | 1.5/2.0 | 108 | 55 % | +8.5 % | +0.079 % | 1.37 | 2.9 % |
| US500 | HOUR_4 | KI long+short 60% | 2.0/4.0 | 19 | 47 % | +8.5 % | +0.446 % | 1.69 | 4.2 % |
| DE40 | HOUR | Regel long+short | 1.5/2.0 | 43 | 65 % | +8.4 % | +0.194 % | 2.30 | 2.1 % |
| SILVER | HOUR | KI long+short 55% | 1.0/3.0 | 38 | 37 % | +8.3 % | +0.217 % | 1.41 | 4.6 % |
| SILVER | HOUR | KI long+short 55% | 1.5/4.5 | 59 | 41 % | +8.2 % | +0.139 % | 1.18 | 11.6 % |
| SILVER | HOUR_4 | Regel long+short | 1.5/4.5 | 9 | 56 % | +8.2 % | +0.907 % | 1.98 | 4.0 % |
| US100 | HOUR_4 | KI long 60% | 1.5/2.0 | 26 | 46 % | +8.1 % | +0.313 % | 1.40 | 7.3 % |
| OIL_CRUDE | MINUTE_15 | KI long 60% | 1.5/2.0 | 148 | 51 % | +8.1 % | +0.055 % | 1.18 | 7.6 % |
| US100 | HOUR_4 | Regel long+short | 1.5/4.5 | 9 | 44 % | +8.0 % | +0.889 % | 2.22 | 4.2 % |
| OIL_CRUDE | HOUR_4 | Regel long+short | 1.5/4.5 | 10 | 50 % | +7.9 % | +0.788 % | 1.60 | 7.3 % |
| US100 | HOUR_4 | Regel long+short | 2.0/4.0 | 8 | 50 % | +7.7 % | +0.967 % | 2.18 | 5.3 % |
| SILVER | HOUR | Regel short | 1.0/3.0 | 33 | 36 % | +7.6 % | +0.231 % | 1.45 | 4.2 % |
| DE40 | HOUR | Regel long+short | 1.5/4.5 | 40 | 48 % | +7.5 % | +0.187 % | 1.85 | 2.1 % |
| OIL_CRUDE | MINUTE_15 | Regel long | 1.0/3.0 | 60 | 40 % | +7.4 % | +0.124 % | 1.49 | 4.8 % |
| US500 | HOUR_4 | KI long+short 60% | 1.5/4.5 | 16 | 44 % | +7.4 % | +0.461 % | 1.74 | 4.1 % |
| US500 | HOUR_4 | KI long 55% | 1.0/3.0 | 12 | 50 % | +7.4 % | +0.614 % | 2.81 | 2.0 % |
| GOLD | HOUR_4 | Regel short | 1.5/4.5 | 6 | 67 % | +7.2 % | +1.206 % | 3.85 | 1.6 % |
| US500 | HOUR | Regel long+short | 1.5/4.5 | 42 | 40 % | +7.2 % | +0.172 % | 1.68 | 3.0 % |
| DE40 | HOUR_4 | Regel long | 2.0/4.0 | 9 | 67 % | +7.2 % | +0.801 % | 3.09 | 2.3 % |
| OIL_CRUDE | MINUTE_15 | Regel long | 1.5/2.0 | 59 | 54 % | +7.2 % | +0.122 % | 1.43 | 2.6 % |
| BTCUSD | MINUTE_15 | Regel short | 1.0/3.0 | 75 | 41 % | +7.2 % | +0.096 % | 1.43 | 4.0 % |
| GOLD | HOUR_4 | Regel short | 1.0/3.0 | 6 | 83 % | +7.2 % | +1.196 % | 7.52 | 1.1 % |
| SILVER | HOUR | Regel short | 1.5/2.0 | 33 | 55 % | +7.1 % | +0.214 % | 1.39 | 5.2 % |
| US500 | HOUR_4 | Regel long+short | 1.0/3.0 | 14 | 43 % | +6.8 % | +0.489 % | 2.67 | 1.6 % |
| BTCUSD | HOUR | KI long+short 60% | 1.0/3.0 | 28 | 36 % | +6.7 % | +0.240 % | 1.34 | 7.4 % |
| US100 | MINUTE_15 | Regel short | 1.5/4.5 | 58 | 36 % | +6.5 % | +0.112 % | 1.60 | 2.1 % |
| US100 | HOUR | Regel long+short | 1.5/4.5 | 50 | 38 % | +6.4 % | +0.127 % | 1.28 | 5.7 % |
| US100 | HOUR | Regel short | 2.0/4.0 | 31 | 48 % | +6.3 % | +0.202 % | 1.41 | 4.6 % |
| BTCUSD | HOUR | KI long+short 60% | 1.5/4.5 | 43 | 40 % | +6.2 % | +0.145 % | 1.18 | 8.0 % |
| BTCUSD | HOUR | Regel short | 1.5/4.5 | 33 | 33 % | +6.1 % | +0.184 % | 1.28 | 6.7 % |
| DE40 | HOUR_4 | KI long+short 55% | 1.0/3.0 | 17 | 41 % | +6.0 % | +0.354 % | 1.92 | 3.7 % |
| US100 | HOUR_4 | Regel short | 1.5/2.0 | 6 | 67 % | +5.9 % | +0.981 % | 4.15 | 1.9 % |
| US500 | HOUR_4 | KI long 60% | 1.0/3.0 | 9 | 56 % | +5.8 % | +0.641 % | 2.77 | 2.0 % |
| US500 | HOUR_4 | KI long 55% | 1.5/4.5 | 14 | 43 % | +5.8 % | +0.411 % | 1.59 | 3.7 % |
| US500 | HOUR_4 | Regel short | 1.5/2.0 | 8 | 75 % | +5.6 % | +0.701 % | 6.52 | 1.0 % |
| DE40 | HOUR_4 | KI long 60% | 1.5/4.5 | 8 | 50 % | +5.5 % | +0.690 % | 2.35 | 3.1 % |
| BTCUSD | HOUR_4 | Regel short | 1.0/3.0 | 14 | 43 % | +5.5 % | +0.391 % | 1.47 | 3.3 % |
| SILVER | HOUR | KI long+short 60% | 2.0/4.0 | 67 | 36 % | +5.4 % | +0.081 % | 1.08 | 21.1 % |
| GOLD | HOUR_4 | Regel short | 2.0/4.0 | 6 | 67 % | +5.4 % | +0.896 % | 2.60 | 2.2 % |
| US500 | HOUR | Regel short | 2.0/4.0 | 25 | 52 % | +5.3 % | +0.213 % | 1.79 | 3.2 % |
| OIL_CRUDE | HOUR_4 | KI long+short 60% | 2.0/4.0 | 17 | 47 % | +5.3 % | +0.313 % | 1.18 | 11.3 % |
| US500 | HOUR_4 | KI long 60% | 2.0/4.0 | 12 | 50 % | +5.3 % | +0.443 % | 1.58 | 4.8 % |
| BTCUSD | HOUR | Regel long+short | 1.5/4.5 | 47 | 34 % | +5.3 % | +0.112 % | 1.17 | 7.8 % |
| US500 | HOUR | Regel long+short | 2.0/4.0 | 38 | 45 % | +5.2 % | +0.137 % | 1.44 | 3.9 % |
| DE40 | HOUR_4 | KI long+short 55% | 2.0/4.0 | 23 | 43 % | +5.1 % | +0.224 % | 1.35 | 8.1 % |
| US500 | HOUR_4 | KI long+short 55% | 1.0/3.0 | 18 | 39 % | +5.1 % | +0.286 % | 1.71 | 4.0 % |
| OIL_CRUDE | MINUTE_15 | Regel long | 2.0/4.0 | 57 | 51 % | +5.0 % | +0.087 % | 1.25 | 4.0 % |
| US100 | HOUR | Regel long+short | 1.0/3.0 | 60 | 32 % | +4.8 % | +0.080 % | 1.25 | 6.6 % |
| US100 | HOUR | Regel short | 1.5/2.0 | 33 | 55 % | +4.8 % | +0.145 % | 1.43 | 4.0 % |
| US500 | HOUR | Regel short | 1.5/4.5 | 25 | 40 % | +4.7 % | +0.187 % | 1.76 | 2.5 % |
| DE40 | HOUR_4 | Regel long+short | 2.0/4.0 | 13 | 54 % | +4.7 % | +0.358 % | 1.61 | 4.1 % |
| US100 | MINUTE_15 | Regel short | 2.0/4.0 | 55 | 40 % | +4.6 % | +0.085 % | 1.40 | 2.9 % |
| OIL_CRUDE | HOUR | Immer kaufen | 1.0/3.0 | 159 | 30 % | +4.6 % | +0.029 % | 1.05 | 18.5 % |
| US100 | HOUR_4 | Regel long | 2.0/4.0 | 6 | 50 % | +4.6 % | +0.760 % | 1.85 | 5.3 % |
| US500 | MINUTE_15 | KI long+short 60% | 2.0/4.0 | 102 | 48 % | +4.5 % | +0.045 % | 1.27 | 5.8 % |
| US500 | HOUR_4 | Regel short | 1.5/4.5 | 8 | 38 % | +4.3 % | +0.544 % | 2.28 | 1.9 % |
| OIL_CRUDE | HOUR | Regel long | 1.5/2.0 | 32 | 50 % | +4.2 % | +0.133 % | 1.22 | 6.6 % |
| DE40 | HOUR | Regel long+short | 2.0/4.0 | 34 | 47 % | +4.1 % | +0.120 % | 1.42 | 2.8 % |
| US500 | MINUTE_15 | Regel short | 2.0/4.0 | 65 | 40 % | +4.0 % | +0.062 % | 1.47 | 2.5 % |
| BTCUSD | MINUTE_15 | Regel long+short | 2.0/4.0 | 101 | 46 % | +4.0 % | +0.040 % | 1.11 | 9.7 % |
| GOLD | HOUR_4 | Regel short | 1.5/2.0 | 6 | 83 % | +4.0 % | +0.664 % | 3.44 | 1.6 % |
| US500 | HOUR_4 | KI long+short 60% | 1.0/3.0 | 14 | 43 % | +4.0 % | +0.283 % | 1.66 | 4.0 % |
| US500 | HOUR_4 | Regel short | 2.0/4.0 | 8 | 50 % | +3.8 % | +0.470 % | 1.87 | 1.9 % |
| DE40 | HOUR | Regel long+short | 1.0/3.0 | 45 | 36 % | +3.7 % | +0.082 % | 1.43 | 2.7 % |
| US100 | HOUR_4 | KI long+short 55% | 1.0/3.0 | 19 | 26 % | +3.7 % | +0.193 % | 1.23 | 8.2 % |
| DE40 | HOUR | KI long+short 55% | 2.0/4.0 | 83 | 42 % | +3.7 % | +0.044 % | 1.13 | 4.0 % |
| DE40 | HOUR_4 | KI long 55% | 1.0/3.0 | 10 | 40 % | +3.6 % | +0.361 % | 1.90 | 2.0 % |
| OIL_CRUDE | MINUTE_15 | KI long 55% | 1.0/3.0 | 71 | 39 % | +3.6 % | +0.051 % | 1.17 | 3.1 % |
| DE40 | HOUR_4 | KI long 60% | 2.0/4.0 | 13 | 38 % | +3.6 % | +0.277 % | 1.45 | 3.5 % |
| OIL_CRUDE | MINUTE_15 | Regel long | 1.5/4.5 | 59 | 46 % | +3.5 % | +0.060 % | 1.19 | 5.1 % |
| US500 | HOUR | Regel short | 1.5/2.0 | 26 | 62 % | +3.5 % | +0.134 % | 1.81 | 1.3 % |
| US500 | HOUR_4 | Regel long+short | 1.5/2.0 | 12 | 58 % | +3.5 % | +0.290 % | 1.81 | 2.5 % |
| US500 | HOUR_4 | Regel long+short | 2.0/4.0 | 11 | 45 % | +3.5 % | +0.314 % | 1.53 | 5.1 % |
| DE40 | HOUR | KI long+short 55% | 1.0/3.0 | 44 | 39 % | +3.4 % | +0.078 % | 1.39 | 2.3 % |
| US500 | HOUR_4 | Regel long+short | 1.5/4.5 | 10 | 40 % | +3.3 % | +0.329 % | 1.73 | 2.5 % |
| DE40 | HOUR_4 | KI long 55% | 2.0/4.0 | 16 | 38 % | +3.3 % | +0.205 % | 1.29 | 4.8 % |
| BTCUSD | MINUTE_15 | Regel long+short | 1.5/4.5 | 112 | 40 % | +3.3 % | +0.029 % | 1.09 | 6.6 % |
| DE40 | HOUR | Regel long | 1.5/2.0 | 26 | 58 % | +3.2 % | +0.124 % | 1.67 | 1.8 % |
| OIL_CRUDE | MINUTE_15 | Regel long+short | 1.0/3.0 | 116 | 33 % | +3.2 % | +0.028 % | 1.10 | 6.7 % |
| DE40 | HOUR | Regel long | 1.5/4.5 | 25 | 48 % | +3.2 % | +0.129 % | 1.57 | 1.8 % |
| US100 | HOUR_4 | KI long 55% | 1.5/2.0 | 29 | 41 % | +3.1 % | +0.106 % | 1.12 | 8.4 % |
| BTCUSD | MINUTE_15 | Regel long+short | 1.5/2.0 | 112 | 49 % | +3.0 % | +0.027 % | 1.09 | 4.7 % |
| OIL_CRUDE | MINUTE_15 | KI long 55% | 1.5/4.5 | 100 | 43 % | +3.0 % | +0.030 % | 1.08 | 8.8 % |
| DE40 | MINUTE_15 | Regel long | 1.5/4.5 | 60 | 47 % | +2.9 % | +0.049 % | 1.42 | 3.4 % |
| DE40 | HOUR_4 | Regel long | 1.0/3.0 | 13 | 38 % | +2.8 % | +0.218 % | 1.62 | 4.6 % |
| DE40 | HOUR | Regel long | 2.0/4.0 | 25 | 48 % | +2.8 % | +0.112 % | 1.40 | 2.3 % |
| BTCUSD | MINUTE_15 | Regel long+short | 1.0/3.0 | 128 | 35 % | +2.8 % | +0.022 % | 1.08 | 7.4 % |
| US100 | HOUR_4 | Regel long+short | 1.0/3.0 | 10 | 30 % | +2.8 % | +0.280 % | 1.44 | 3.9 % |
| US500 | MINUTE_15 | Regel short | 1.5/4.5 | 66 | 33 % | +2.8 % | +0.042 % | 1.34 | 1.8 % |
| DE40 | HOUR_4 | KI long 55% | 1.5/4.5 | 13 | 31 % | +2.8 % | +0.214 % | 1.35 | 5.4 % |
| US500 | HOUR_4 | Regel long | 1.0/3.0 | 8 | 38 % | +2.8 % | +0.346 % | 1.92 | 2.6 % |
| OIL_CRUDE | HOUR_4 | KI long+short 55% | 2.0/4.0 | 18 | 44 % | +2.7 % | +0.153 % | 1.09 | 15.8 % |
| DE40 | HOUR | KI long 55% | 2.0/4.0 | 54 | 43 % | +2.7 % | +0.051 % | 1.13 | 5.3 % |
| DE40 | HOUR_4 | Regel long | 1.5/2.0 | 11 | 55 % | +2.7 % | +0.249 % | 1.66 | 3.3 % |
| US500 | HOUR | Regel long+short | 1.5/2.0 | 43 | 51 % | +2.7 % | +0.063 % | 1.29 | 3.0 % |
| GOLD | HOUR_4 | Regel long+short | 1.0/3.0 | 10 | 50 % | +2.6 % | +0.262 % | 1.57 | 2.8 % |
| US100 | HOUR_4 | Regel long | 1.5/4.5 | 6 | 33 % | +2.6 % | +0.426 % | 1.45 | 5.6 % |
| US500 | HOUR_4 | KI long+short 55% | 1.5/2.0 | 41 | 46 % | +2.5 % | +0.062 % | 1.13 | 3.8 % |
| OIL_CRUDE | MINUTE_15 | Regel long+short | 1.5/2.0 | 108 | 46 % | +2.5 % | +0.023 % | 1.07 | 4.4 % |
| US500 | HOUR_4 | Regel short | 1.0/3.0 | 8 | 38 % | +2.5 % | +0.314 % | 1.94 | 1.6 % |
| DE40 | MINUTE_15 | Regel long | 2.0/4.0 | 60 | 48 % | +2.5 % | +0.042 % | 1.32 | 3.9 % |
| US500 | HOUR_4 | KI long 60% | 1.5/4.5 | 11 | 45 % | +2.4 % | +0.222 % | 1.33 | 4.8 % |
| DE40 | MINUTE_15 | Regel long+short | 1.0/3.0 | 108 | 39 % | +2.4 % | +0.022 % | 1.22 | 2.2 % |
| US500 | HOUR | KI long+short 55% | 1.5/2.0 | 135 | 50 % | +2.3 % | +0.017 % | 1.07 | 7.5 % |
| DE40 | MINUTE_15 | Regel long | 1.5/2.0 | 61 | 51 % | +2.2 % | +0.036 % | 1.34 | 2.0 % |
| SILVER | MINUTE_15 | KI long+short 60% | 1.5/2.0 | 165 | 46 % | +2.1 % | +0.013 % | 1.04 | 11.7 % |
| US100 | HOUR_4 | Regel long+short | 1.5/2.0 | 9 | 44 % | +2.1 % | +0.233 % | 1.32 | 4.9 % |
| DE40 | HOUR_4 | KI long+short 60% | 1.0/3.0 | 12 | 33 % | +2.0 % | +0.170 % | 1.36 | 3.1 % |
| DE40 | HOUR | Regel short | 1.5/2.0 | 26 | 54 % | +2.0 % | +0.076 % | 1.39 | 2.2 % |
| US100 | HOUR_4 | KI long 55% | 1.0/3.0 | 14 | 21 % | +2.0 % | +0.140 % | 1.15 | 6.4 % |
| OIL_CRUDE | HOUR | Regel long+short | 1.5/2.0 | 49 | 45 % | +1.9 % | +0.039 % | 1.06 | 8.2 % |
| GOLD | MINUTE_15 | Regel long | 2.0/4.0 | 56 | 50 % | +1.9 % | +0.033 % | 1.20 | 1.9 % |
| OIL_CRUDE | HOUR_4 | Regel short | 1.5/2.0 | 8 | 50 % | +1.9 % | +0.232 % | 1.17 | 5.3 % |
| EURUSD | HOUR | KI long+short 55% | 1.0/3.0 | 62 | 42 % | +1.8 % | +0.029 % | 1.35 | 1.1 % |
| DE40 | MINUTE_15 | Regel long+short | 1.5/4.5 | 96 | 42 % | +1.8 % | +0.019 % | 1.14 | 4.5 % |
| EURUSD | HOUR_4 | KI long+short 55% | 1.5/2.0 | 38 | 55 % | +1.7 % | +0.046 % | 1.27 | 3.0 % |
| DE40 | MINUTE_15 | Regel long | 1.0/3.0 | 63 | 40 % | +1.7 % | +0.027 % | 1.27 | 1.6 % |
| US500 | MINUTE_15 | KI long+short 55% | 1.5/4.5 | 116 | 39 % | +1.7 % | +0.015 % | 1.09 | 5.9 % |
| EURUSD | HOUR_4 | Regel short | 1.5/4.5 | 4 | 75 % | +1.7 % | +0.420 % | 4.55 | 0.5 % |
| BTCUSD | HOUR_4 | Regel long+short | 1.5/2.0 | 19 | 47 % | +1.7 % | +0.088 % | 1.08 | 10.3 % |
| GOLD | MINUTE_15 | Regel long | 1.5/2.0 | 58 | 53 % | +1.7 % | +0.029 % | 1.22 | 1.9 % |
| US500 | HOUR_4 | KI long+short 60% | 1.5/2.0 | 36 | 44 % | +1.6 % | +0.045 % | 1.10 | 3.5 % |
| EURUSD | HOUR | Regel short | 2.0/4.0 | 29 | 55 % | +1.6 % | +0.054 % | 1.52 | 0.9 % |
| DE40 | HOUR_4 | KI long 60% | 1.5/2.0 | 28 | 46 % | +1.5 % | +0.054 % | 1.11 | 5.7 % |
| DE40 | HOUR | KI long 55% | 1.0/3.0 | 27 | 37 % | +1.5 % | +0.056 % | 1.26 | 2.2 % |
| BTCUSD | MINUTE_15 | KI long+short 60% | 2.0/4.0 | 126 | 48 % | +1.5 % | +0.012 % | 1.03 | 16.4 % |
| US100 | MINUTE_15 | Regel short | 1.0/3.0 | 59 | 29 % | +1.5 % | +0.026 % | 1.16 | 2.2 % |
| BTCUSD | HOUR_4 | Regel long+short | 1.0/3.0 | 20 | 35 % | +1.5 % | +0.075 % | 1.08 | 9.4 % |
| OIL_CRUDE | HOUR_4 | Regel long+short | 1.0/3.0 | 11 | 36 % | +1.5 % | +0.135 % | 1.12 | 5.2 % |
| DE40 | MINUTE_15 | KI long 60% | 1.5/4.5 | 48 | 42 % | +1.5 % | +0.031 % | 1.22 | 3.3 % |
| GOLD | HOUR | KI long+short 55% | 1.5/4.5 | 60 | 38 % | +1.5 % | +0.024 % | 1.05 | 11.6 % |
| OIL_CRUDE | HOUR_4 | KI long 55% | 1.0/3.0 | 13 | 31 % | +1.4 % | +0.111 % | 1.10 | 12.4 % |
| DE40 | HOUR | Regel long | 1.0/3.0 | 27 | 33 % | +1.4 % | +0.053 % | 1.27 | 1.9 % |
| BTCUSD | MINUTE_15 | KI long 60% | 1.0/3.0 | 40 | 42 % | +1.4 % | +0.036 % | 1.14 | 3.5 % |
| US500 | MINUTE_15 | KI long+short 60% | 1.5/4.5 | 82 | 43 % | +1.4 % | +0.017 % | 1.11 | 6.4 % |
| DE40 | HOUR_4 | KI long+short 60% | 2.0/4.0 | 19 | 37 % | +1.4 % | +0.072 % | 1.11 | 6.2 % |
| EURUSD | HOUR_4 | Regel short | 2.0/4.0 | 4 | 75 % | +1.4 % | +0.340 % | 3.19 | 0.6 % |
| GOLD | MINUTE_15 | Regel long | 1.5/4.5 | 58 | 45 % | +1.4 % | +0.023 % | 1.15 | 2.8 % |
| US100 | MINUTE_15 | Regel short | 1.5/2.0 | 58 | 45 % | +1.3 % | +0.023 % | 1.14 | 2.7 % |
| OIL_CRUDE | MINUTE_15 | KI long+short 55% | 1.5/4.5 | 114 | 45 % | +1.3 % | +0.012 % | 1.03 | 10.7 % |
| EURUSD | HOUR_4 | Regel short | 1.0/3.0 | 4 | 75 % | +1.3 % | +0.332 % | 4.85 | 0.3 % |
| US500 | HOUR | Regel long+short | 1.0/3.0 | 47 | 32 % | +1.2 % | +0.027 % | 1.12 | 4.5 % |
| US500 | MINUTE_15 | Regel short | 1.0/3.0 | 69 | 30 % | +1.2 % | +0.018 % | 1.18 | 2.1 % |
| US500 | HOUR_4 | Regel long | 1.5/2.0 | 8 | 50 % | +1.2 % | +0.153 % | 1.32 | 2.5 % |
| DE40 | MINUTE_15 | Regel long+short | 1.5/2.0 | 98 | 49 % | +1.2 % | +0.012 % | 1.11 | 2.6 % |
| US500 | HOUR | Regel long | 1.5/4.5 | 31 | 32 % | +1.1 % | +0.036 % | 1.12 | 3.3 % |
| US500 | MINUTE_15 | KI long 60% | 2.0/4.0 | 60 | 42 % | +1.1 % | +0.018 % | 1.11 | 3.4 % |
| DE40 | HOUR_4 | KI long 60% | 1.0/3.0 | 6 | 33 % | +1.0 % | +0.167 % | 1.33 | 2.3 % |
| GOLD | HOUR | KI long+short 60% | 1.5/4.5 | 52 | 37 % | +1.0 % | +0.019 % | 1.04 | 7.3 % |
| OIL_CRUDE | MINUTE_15 | KI long+short 55% | 1.0/3.0 | 86 | 38 % | +0.9 % | +0.011 % | 1.03 | 4.8 % |
| US500 | HOUR | Regel long | 1.0/3.0 | 31 | 29 % | +0.9 % | +0.029 % | 1.14 | 3.3 % |
| DE40 | HOUR_4 | Regel long+short | 1.0/3.0 | 19 | 32 % | +0.9 % | +0.047 % | 1.12 | 6.3 % |
| SILVER | HOUR | Regel short | 1.5/4.5 | 32 | 31 % | +0.9 % | +0.027 % | 1.03 | 10.1 % |
| DE40 | HOUR_4 | Regel long | 1.5/4.5 | 11 | 36 % | +0.9 % | +0.079 % | 1.14 | 5.0 % |
| DE40 | HOUR | Regel short | 1.5/4.5 | 26 | 31 % | +0.8 % | +0.032 % | 1.11 | 2.2 % |
| DE40 | HOUR | Regel short | 1.0/3.0 | 27 | 30 % | +0.8 % | +0.031 % | 1.15 | 1.6 % |
| US500 | HOUR | Regel long | 2.0/4.0 | 28 | 36 % | +0.8 % | +0.028 % | 1.08 | 3.8 % |
| OIL_CRUDE | MINUTE_15 | KI long 60% | 2.0/4.0 | 95 | 48 % | +0.8 % | +0.008 % | 1.02 | 10.3 % |
| DE40 | HOUR | KI long+short 60% | 2.0/4.0 | 59 | 41 % | +0.7 % | +0.012 % | 1.03 | 5.2 % |
| DE40 | HOUR_4 | Regel long+short | 1.5/4.5 | 15 | 33 % | +0.7 % | +0.047 % | 1.08 | 8.9 % |
| GOLD | HOUR | KI long 55% | 2.0/4.0 | 38 | 45 % | +0.7 % | +0.019 % | 1.03 | 8.5 % |
| DE40 | MINUTE_15 | KI long+short 55% | 1.0/3.0 | 104 | 40 % | +0.7 % | +0.006 % | 1.05 | 5.4 % |
| BTCUSD | HOUR | Regel long | 1.5/2.0 | 28 | 43 % | +0.6 % | +0.021 % | 1.04 | 7.5 % |
| GOLD | HOUR_4 | KI long 55% | 1.0/3.0 | 12 | 25 % | +0.6 % | +0.049 % | 1.08 | 4.3 % |
| SILVER | MINUTE_15 | KI long 60% | 1.0/3.0 | 39 | 33 % | +0.6 % | +0.015 % | 1.06 | 4.0 % |
| SILVER | HOUR | KI long+short 60% | 1.0/3.0 | 29 | 28 % | +0.6 % | +0.019 % | 1.03 | 5.8 % |
| EURUSD | HOUR_4 | Regel short | 1.5/2.0 | 4 | 75 % | +0.6 % | +0.138 % | 2.17 | 0.5 % |
| EURUSD | HOUR | KI long+short 60% | 1.0/3.0 | 46 | 41 % | +0.5 % | +0.012 % | 1.13 | 1.1 % |
| DE40 | MINUTE_15 | KI long+short 60% | 1.5/4.5 | 87 | 43 % | +0.5 % | +0.006 % | 1.04 | 5.5 % |
| BTCUSD | HOUR | Regel short | 1.0/3.0 | 35 | 26 % | +0.4 % | +0.012 % | 1.02 | 4.8 % |
| BTCUSD | MINUTE_15 | KI long+short 60% | 1.0/3.0 | 62 | 37 % | +0.4 % | +0.007 % | 1.02 | 7.2 % |
| US500 | MINUTE_15 | Regel short | 1.5/2.0 | 66 | 47 % | +0.4 % | +0.006 % | 1.06 | 1.4 % |
| OIL_CRUDE | MINUTE_15 | Regel long+short | 2.0/4.0 | 94 | 44 % | +0.4 % | +0.004 % | 1.01 | 6.3 % |
| US100 | HOUR | Regel long+short | 2.0/4.0 | 43 | 42 % | +0.4 % | +0.008 % | 1.02 | 8.0 % |
| GOLD | MINUTE_15 | KI long 60% | 1.5/2.0 | 80 | 49 % | +0.3 % | +0.004 % | 1.03 | 4.6 % |
| US500 | HOUR_4 | Regel long | 2.0/4.0 | 8 | 38 % | +0.3 % | +0.037 % | 1.05 | 5.1 % |
| DE40 | HOUR_4 | Immer kaufen | 2.0/4.0 | 25 | 36 % | +0.3 % | +0.011 % | 1.01 | 7.4 % |
| US100 | HOUR | KI long+short 55% | 1.0/3.0 | 40 | 28 % | +0.3 % | +0.007 % | 1.02 | 7.2 % |
| EURUSD | HOUR | Regel short | 1.5/4.5 | 34 | 38 % | +0.2 % | +0.007 % | 1.06 | 1.6 % |
| DE40 | HOUR_4 | KI long+short 60% | 1.5/2.0 | 39 | 44 % | +0.2 % | +0.006 % | 1.01 | 6.2 % |
| DE40 | MINUTE_15 | Regel short | 1.0/3.0 | 58 | 36 % | +0.2 % | +0.004 % | 1.04 | 1.5 % |
| EURUSD | HOUR | KI long 55% | 1.0/3.0 | 31 | 35 % | +0.2 % | +0.007 % | 1.07 | 1.0 % |
| US100 | HOUR_4 | KI long 60% | 1.0/3.0 | 10 | 20 % | +0.2 % | +0.022 % | 1.02 | 5.6 % |
| US100 | HOUR_4 | KI long+short 60% | 1.0/3.0 | 10 | 20 % | +0.2 % | +0.022 % | 1.02 | 5.6 % |
| BTCUSD | HOUR | KI long 60% | 1.0/3.0 | 8 | 25 % | +0.2 % | +0.025 % | 1.04 | 4.4 % |
| US100 | MINUTE_15 | Regel long+short | 2.0/4.0 | 88 | 39 % | +0.2 % | +0.002 % | 1.01 | 3.8 % |
| EURUSD | HOUR_4 | KI long+short 60% | 1.0/3.0 | 3 | 33 % | +0.2 % | +0.063 % | 1.33 | 0.6 % |
| SILVER | HOUR_4 | Regel long+short | 2.0/4.0 | 8 | 50 % | +0.2 % | +0.021 % | 1.02 | 7.5 % |
| DE40 | MINUTE_15 | KI long 55% | 2.0/4.0 | 92 | 48 % | +0.2 % | +0.002 % | 1.01 | 5.2 % |
| GOLD | MINUTE_15 | Regel long+short | 1.5/2.0 | 99 | 46 % | +0.1 % | +0.001 % | 1.01 | 2.6 % |
| EURUSD | HOUR | Regel short | 1.0/3.0 | 36 | 36 % | +0.1 % | +0.003 % | 1.04 | 1.3 % |
| DE40 | HOUR | KI long 55% | 1.5/4.5 | 38 | 32 % | +0.1 % | +0.002 % | 1.01 | 2.7 % |
| GOLD | MINUTE_15 | KI long+short 60% | 2.0/4.0 | 129 | 51 % | +0.0 % | +0.000 % | 1.00 | 9.9 % |
| EURUSD | MINUTE_15 | Regel short | 1.5/4.5 | 56 | 39 % | +0.0 % | +0.000 % | 1.01 | 0.6 % |
| US100 | HOUR | Regel long+short | 1.5/2.0 | 52 | 42 % | +0.0 % | +0.000 % | 1.00 | 6.7 % |
| US500 | MINUTE_15 | KI long+short 60% | 1.0/3.0 | 58 | 40 % | -0.0 % | -0.000 % | 1.00 | 2.5 % |
| BTCUSD | HOUR | Regel long+short | 1.5/2.0 | 49 | 41 % | -0.0 % | -0.001 % | 1.00 | 10.9 % |
| US100 | MINUTE_15 | Regel long+short | 1.5/4.5 | 97 | 31 % | -0.0 % | -0.000 % | 1.00 | 6.3 % |
| EURUSD | HOUR_4 | Regel long+short | 1.0/3.0 | 9 | 33 % | -0.1 % | -0.008 % | 0.96 | 0.9 % |
| OIL_CRUDE | MINUTE_15 | KI long 60% | 1.0/3.0 | 44 | 39 % | -0.1 % | -0.002 % | 0.99 | 3.7 % |
| SILVER | MINUTE_15 | Regel long | 2.0/4.0 | 58 | 36 % | -0.1 % | -0.002 % | 0.99 | 4.5 % |
| DE40 | HOUR_4 | Regel short | 1.5/2.0 | 11 | 45 % | -0.1 % | -0.011 % | 0.98 | 2.8 % |
| US100 | MINUTE_15 | Regel long+short | 1.5/2.0 | 101 | 42 % | -0.1 % | -0.001 % | 0.99 | 4.5 % |
| EURUSD | HOUR_4 | KI long+short 60% | 1.5/2.0 | 29 | 48 % | -0.1 % | -0.005 % | 0.97 | 2.7 % |
| US500 | MINUTE_15 | KI long+short 55% | 2.0/4.0 | 154 | 44 % | -0.1 % | -0.001 % | 0.99 | 8.3 % |
| GOLD | HOUR_4 | Regel long | 1.0/3.0 | 6 | 33 % | -0.2 % | -0.027 % | 0.95 | 3.2 % |
| BTCUSD | HOUR | KI long+short 55% | 1.5/2.0 | 131 | 42 % | -0.2 % | -0.001 % | 1.00 | 17.6 % |
| BTCUSD | HOUR | KI long 55% | 1.0/3.0 | 19 | 26 % | -0.2 % | -0.010 % | 0.98 | 3.4 % |
| OIL_CRUDE | MINUTE_15 | KI long 60% | 1.5/4.5 | 66 | 41 % | -0.2 % | -0.003 % | 0.99 | 8.9 % |
| DE40 | MINUTE_15 | KI long+short 60% | 1.0/3.0 | 65 | 37 % | -0.2 % | -0.003 % | 0.97 | 4.9 % |
| DE40 | HOUR_4 | Regel long+short | 1.5/2.0 | 16 | 44 % | -0.2 % | -0.014 % | 0.97 | 6.0 % |
| EURUSD | MINUTE_15 | Regel short | 1.0/3.0 | 57 | 40 % | -0.2 % | -0.004 % | 0.91 | 0.5 % |
| GOLD | MINUTE_15 | KI long 60% | 1.0/3.0 | 38 | 45 % | -0.3 % | -0.007 % | 0.95 | 2.9 % |
| US500 | MINUTE_15 | Regel long+short | 2.0/4.0 | 101 | 41 % | -0.3 % | -0.003 % | 0.98 | 4.2 % |
| GOLD | MINUTE_15 | Regel long+short | 2.0/4.0 | 89 | 44 % | -0.3 % | -0.003 % | 0.98 | 3.2 % |
| BTCUSD | HOUR_4 | KI long 60% | 1.0/3.0 | 5 | 20 % | -0.4 % | -0.070 % | 0.96 | 8.1 % |
| GOLD | MINUTE_15 | Regel long | 1.0/3.0 | 61 | 38 % | -0.4 % | -0.006 % | 0.96 | 1.9 % |
| GOLD | HOUR_4 | Regel long | 1.5/4.5 | 6 | 33 % | -0.4 % | -0.066 % | 0.92 | 4.9 % |
| GOLD | MINUTE_15 | KI long 60% | 2.0/4.0 | 61 | 54 % | -0.4 % | -0.007 % | 0.96 | 5.1 % |
| EURUSD | HOUR_4 | Regel long+short | 1.5/4.5 | 8 | 38 % | -0.4 % | -0.051 % | 0.79 | 1.2 % |
| US500 | MINUTE_15 | KI long 60% | 1.0/3.0 | 24 | 29 % | -0.5 % | -0.020 % | 0.84 | 1.6 % |
| GOLD | HOUR | Regel short | 1.0/3.0 | 35 | 31 % | -0.5 % | -0.014 % | 0.96 | 3.8 % |
| BTCUSD | MINUTE_15 | KI long+short 60% | 1.5/4.5 | 89 | 44 % | -0.5 % | -0.006 % | 0.99 | 6.7 % |
| SILVER | HOUR_4 | Regel long+short | 1.0/3.0 | 13 | 31 % | -0.5 % | -0.042 % | 0.96 | 5.6 % |
| US500 | MINUTE_15 | Regel long+short | 1.5/4.5 | 114 | 33 % | -0.6 % | -0.005 % | 0.96 | 3.9 % |
| US500 | HOUR_4 | KI long 55% | 2.0/4.0 | 16 | 38 % | -0.6 % | -0.035 % | 0.96 | 6.2 % |
| EURUSD | HOUR_4 | KI long 60% | 1.0/3.0 | 2 | 0 % | -0.6 % | -0.284 % | 0.00 | 0.6 % |
| DE40 | HOUR | KI long 60% | 2.0/4.0 | 39 | 38 % | -0.6 % | -0.015 % | 0.96 | 4.7 % |
| EURUSD | MINUTE_15 | Regel short | 2.0/4.0 | 56 | 41 % | -0.6 % | -0.011 % | 0.85 | 0.8 % |
| DE40 | MINUTE_15 | KI long 60% | 2.0/4.0 | 70 | 41 % | -0.6 % | -0.009 % | 0.95 | 5.2 % |
| EURUSD | HOUR_4 | KI long+short 55% | 1.0/3.0 | 6 | 17 % | -0.6 % | -0.103 % | 0.56 | 1.4 % |
| EURUSD | MINUTE_15 | Regel short | 1.5/2.0 | 56 | 52 % | -0.6 % | -0.011 % | 0.78 | 0.9 % |
| US500 | MINUTE_15 | KI long+short 55% | 1.0/3.0 | 86 | 37 % | -0.6 % | -0.007 % | 0.94 | 2.6 % |
| DE40 | HOUR_4 | Regel short | 1.0/3.0 | 12 | 25 % | -0.6 % | -0.054 % | 0.88 | 3.9 % |
| EURUSD | HOUR_4 | Regel long+short | 2.0/4.0 | 7 | 43 % | -0.7 % | -0.098 % | 0.68 | 1.2 % |
| OIL_CRUDE | HOUR_4 | KI long+short 55% | 1.0/3.0 | 14 | 29 % | -0.7 % | -0.050 % | 0.96 | 12.4 % |
| DE40 | HOUR | KI long 60% | 1.5/4.5 | 32 | 28 % | -0.7 % | -0.023 % | 0.93 | 3.1 % |
| OIL_CRUDE | MINUTE_15 | KI long 55% | 1.5/2.0 | 237 | 47 % | -0.7 % | -0.003 % | 0.99 | 17.4 % |
| EURUSD | HOUR_4 | Regel long+short | 1.5/2.0 | 8 | 38 % | -0.7 % | -0.093 % | 0.62 | 1.5 % |
| DE40 | MINUTE_15 | Regel short | 1.5/2.0 | 56 | 46 % | -0.8 % | -0.013 % | 0.89 | 1.7 % |
| DE40 | HOUR | Regel short | 2.0/4.0 | 24 | 33 % | -0.8 % | -0.031 % | 0.91 | 2.9 % |
| GOLD | HOUR_4 | Regel long+short | 1.5/2.0 | 10 | 50 % | -0.8 % | -0.076 % | 0.89 | 3.6 % |
| US100 | HOUR | KI long+short 60% | 2.0/4.0 | 54 | 35 % | -0.8 % | -0.014 % | 0.98 | 9.1 % |
| EURUSD | HOUR | KI long 60% | 1.5/4.5 | 35 | 34 % | -0.8 % | -0.022 % | 0.84 | 1.3 % |
| EURUSD | HOUR | Regel short | 1.5/2.0 | 34 | 47 % | -0.8 % | -0.023 % | 0.78 | 1.7 % |
| DE40 | MINUTE_15 | Regel long+short | 2.0/4.0 | 92 | 41 % | -0.8 % | -0.009 % | 0.95 | 5.5 % |
| OIL_CRUDE | MINUTE_15 | KI long+short 60% | 1.5/4.5 | 73 | 41 % | -0.8 % | -0.011 % | 0.97 | 9.9 % |
| GOLD | MINUTE_15 | KI long 55% | 1.0/3.0 | 48 | 42 % | -0.8 % | -0.017 % | 0.89 | 3.6 % |
| EURUSD | HOUR | Regel long+short | 1.5/2.0 | 53 | 47 % | -0.9 % | -0.016 % | 0.84 | 1.9 % |
| US100 | HOUR_4 | Regel long | 1.5/2.0 | 6 | 33 % | -0.9 % | -0.143 % | 0.85 | 5.6 % |
| DE40 | MINUTE_15 | KI long 55% | 1.0/3.0 | 53 | 40 % | -0.9 % | -0.017 % | 0.86 | 4.3 % |
| US500 | HOUR | Regel short | 1.0/3.0 | 27 | 30 % | -0.9 % | -0.033 % | 0.85 | 4.0 % |
| DE40 | MINUTE_15 | Regel short | 1.5/4.5 | 56 | 38 % | -0.9 % | -0.016 % | 0.88 | 2.0 % |
| EURUSD | HOUR_4 | KI long+short 60% | 2.0/4.0 | 11 | 45 % | -0.9 % | -0.084 % | 0.69 | 2.5 % |
| DE40 | MINUTE_15 | KI long 60% | 1.0/3.0 | 37 | 32 % | -1.0 % | -0.026 % | 0.81 | 3.5 % |
| BTCUSD | MINUTE_15 | KI long 55% | 1.0/3.0 | 60 | 42 % | -1.0 % | -0.016 % | 0.95 | 8.5 % |
| EURUSD | HOUR | KI long 60% | 1.0/3.0 | 23 | 26 % | -1.0 % | -0.043 % | 0.63 | 1.3 % |
| GOLD | HOUR | KI long 60% | 2.0/4.0 | 35 | 40 % | -1.0 % | -0.029 % | 0.95 | 7.5 % |
| EURUSD | HOUR_4 | Regel long | 1.5/2.0 | 5 | 20 % | -1.0 % | -0.202 % | 0.32 | 1.5 % |
| SILVER | HOUR | Regel long+short | 1.0/3.0 | 59 | 27 % | -1.0 % | -0.017 % | 0.97 | 9.4 % |
| EURUSD | MINUTE_15 | KI long 60% | 1.0/3.0 | 20 | 30 % | -1.1 % | -0.055 % | 0.31 | 1.1 % |
| EURUSD | HOUR_4 | KI long 55% | 1.0/3.0 | 4 | 0 % | -1.1 % | -0.284 % | 0.00 | 1.1 % |
| EURUSD | MINUTE_15 | KI long 55% | 1.5/4.5 | 31 | 39 % | -1.2 % | -0.037 % | 0.48 | 1.4 % |
| EURUSD | MINUTE_15 | KI long 55% | 1.0/3.0 | 27 | 33 % | -1.2 % | -0.044 % | 0.40 | 1.2 % |
| US500 | MINUTE_15 | KI long+short 60% | 1.5/2.0 | 149 | 49 % | -1.2 % | -0.008 % | 0.94 | 6.9 % |
| OIL_CRUDE | MINUTE_15 | Regel long+short | 1.5/4.5 | 104 | 38 % | -1.3 % | -0.012 % | 0.97 | 7.9 % |
| SILVER | MINUTE_15 | KI long+short 55% | 2.0/4.0 | 180 | 46 % | -1.3 % | -0.007 % | 0.98 | 14.3 % |
| US500 | HOUR | Regel long | 1.5/2.0 | 31 | 39 % | -1.3 % | -0.043 % | 0.84 | 3.0 % |
| US500 | HOUR | KI long+short 60% | 1.5/2.0 | 120 | 48 % | -1.4 % | -0.011 % | 0.96 | 8.8 % |
| EURUSD | HOUR_4 | Regel long | 1.5/4.5 | 5 | 20 % | -1.4 % | -0.275 % | 0.07 | 1.5 % |
| OIL_CRUDE | HOUR_4 | KI long 60% | 1.5/4.5 | 16 | 31 % | -1.4 % | -0.087 % | 0.94 | 17.0 % |
| OIL_CRUDE | HOUR_4 | KI long+short 60% | 1.5/4.5 | 16 | 31 % | -1.4 % | -0.087 % | 0.94 | 17.0 % |
| EURUSD | HOUR_4 | Regel long | 1.0/3.0 | 5 | 0 % | -1.4 % | -0.281 % | 0.00 | 1.4 % |
| GOLD | MINUTE_15 | Regel short | 1.5/2.0 | 59 | 42 % | -1.4 % | -0.024 % | 0.86 | 2.4 % |
| OIL_CRUDE | HOUR | Regel long | 1.5/4.5 | 32 | 28 % | -1.4 % | -0.044 % | 0.94 | 8.7 % |
| EURUSD | MINUTE_15 | Regel long+short | 2.0/4.0 | 82 | 39 % | -1.4 % | -0.017 % | 0.76 | 1.5 % |
| EURUSD | HOUR | KI long+short 60% | 1.5/4.5 | 56 | 32 % | -1.4 % | -0.026 % | 0.80 | 2.0 % |
| US500 | HOUR_4 | Regel long | 1.5/4.5 | 7 | 29 % | -1.4 % | -0.205 % | 0.68 | 3.9 % |
| GOLD | MINUTE_15 | KI long+short 60% | 1.0/3.0 | 79 | 42 % | -1.5 % | -0.018 % | 0.89 | 4.5 % |
| OIL_CRUDE | HOUR_4 | Regel long+short | 1.5/2.0 | 11 | 45 % | -1.5 % | -0.132 % | 0.91 | 9.7 % |
| GOLD | HOUR_4 | Regel long | 1.5/2.0 | 6 | 33 % | -1.5 % | -0.243 % | 0.72 | 3.5 % |
| DE40 | HOUR_4 | Regel short | 2.0/4.0 | 9 | 33 % | -1.5 % | -0.162 % | 0.80 | 7.4 % |
| BTCUSD | HOUR | Regel long+short | 2.0/4.0 | 38 | 39 % | -1.5 % | -0.039 % | 0.95 | 9.2 % |
| SILVER | MINUTE_15 | Regel short | 2.0/4.0 | 60 | 40 % | -1.5 % | -0.026 % | 0.93 | 10.2 % |
| US500 | MINUTE_15 | KI long 55% | 2.0/4.0 | 91 | 42 % | -1.6 % | -0.017 % | 0.90 | 6.9 % |
| DE40 | HOUR_4 | KI long 55% | 1.5/2.0 | 29 | 41 % | -1.6 % | -0.055 % | 0.90 | 5.7 % |
| GOLD | MINUTE_15 | Regel short | 2.0/4.0 | 58 | 40 % | -1.6 % | -0.028 % | 0.87 | 4.7 % |
| DE40 | HOUR | KI long+short 60% | 1.5/4.5 | 40 | 28 % | -1.6 % | -0.040 % | 0.88 | 4.1 % |
| EURUSD | MINUTE_15 | KI long 60% | 1.5/4.5 | 22 | 27 % | -1.6 % | -0.075 % | 0.20 | 1.7 % |
| US500 | HOUR | KI long+short 60% | 2.0/4.0 | 68 | 46 % | -1.6 % | -0.024 % | 0.93 | 10.3 % |
| DE40 | HOUR | KI long 60% | 1.5/2.0 | 61 | 44 % | -1.7 % | -0.027 % | 0.90 | 5.5 % |
| EURUSD | MINUTE_15 | KI long+short 60% | 1.0/3.0 | 40 | 30 % | -1.7 % | -0.042 % | 0.40 | 1.7 % |
| EURUSD | HOUR | KI long+short 55% | 1.5/4.5 | 75 | 35 % | -1.7 % | -0.023 % | 0.82 | 2.8 % |
| OIL_CRUDE | HOUR | Regel short | 1.5/4.5 | 31 | 29 % | -1.7 % | -0.055 % | 0.93 | 16.6 % |
| OIL_CRUDE | HOUR_4 | KI long 60% | 1.0/3.0 | 8 | 25 % | -1.7 % | -0.214 % | 0.82 | 6.2 % |
| OIL_CRUDE | HOUR_4 | KI long+short 60% | 1.0/3.0 | 8 | 25 % | -1.7 % | -0.214 % | 0.82 | 6.2 % |
| EURUSD | MINUTE_15 | Regel long | 1.0/3.0 | 54 | 24 % | -1.7 % | -0.032 % | 0.47 | 1.8 % |
| EURUSD | MINUTE_15 | Regel long+short | 1.5/4.5 | 89 | 33 % | -1.7 % | -0.020 % | 0.71 | 2.1 % |
| EURUSD | HOUR | Regel long | 1.5/2.0 | 36 | 36 % | -1.8 % | -0.049 % | 0.58 | 2.1 % |
| US500 | MINUTE_15 | KI long 55% | 1.5/4.5 | 59 | 32 % | -1.8 % | -0.030 % | 0.82 | 4.2 % |
| DE40 | HOUR_4 | KI long+short 60% | 1.5/4.5 | 12 | 33 % | -1.8 % | -0.148 % | 0.78 | 6.0 % |
| EURUSD | MINUTE_15 | Regel long | 1.5/4.5 | 53 | 28 % | -1.8 % | -0.034 % | 0.53 | 2.1 % |
| EURUSD | HOUR | Regel long+short | 1.5/4.5 | 51 | 29 % | -1.8 % | -0.035 % | 0.73 | 2.8 % |
| SILVER | MINUTE_15 | KI long 60% | 1.5/2.0 | 74 | 45 % | -1.9 % | -0.025 % | 0.91 | 8.1 % |
| US100 | HOUR_4 | Regel long | 1.0/3.0 | 6 | 17 % | -1.9 % | -0.310 % | 0.64 | 5.2 % |
| EURUSD | HOUR_4 | Regel long | 2.0/4.0 | 5 | 20 % | -1.9 % | -0.376 % | 0.05 | 2.0 % |
| EURUSD | MINUTE_15 | Regel long | 1.5/2.0 | 53 | 36 % | -1.9 % | -0.036 % | 0.48 | 2.3 % |
| US500 | MINUTE_15 | KI long 55% | 1.0/3.0 | 37 | 24 % | -1.9 % | -0.053 % | 0.60 | 3.1 % |
| DE40 | HOUR | KI long+short 55% | 1.5/4.5 | 59 | 31 % | -2.0 % | -0.033 % | 0.90 | 4.1 % |
| EURUSD | MINUTE_15 | Regel long | 2.0/4.0 | 51 | 31 % | -2.0 % | -0.039 % | 0.50 | 2.3 % |
| SILVER | MINUTE_15 | Regel long | 1.5/2.0 | 60 | 38 % | -2.0 % | -0.034 % | 0.89 | 5.3 % |
| US100 | HOUR_4 | KI long 60% | 1.5/4.5 | 14 | 21 % | -2.0 % | -0.145 % | 0.89 | 8.3 % |
| EURUSD | HOUR | KI long 55% | 1.5/4.5 | 45 | 29 % | -2.0 % | -0.045 % | 0.69 | 2.2 % |
| US100 | MINUTE_15 | Regel long | 1.5/2.0 | 65 | 42 % | -2.0 % | -0.031 % | 0.83 | 5.5 % |
| SILVER | MINUTE_15 | Regel long | 1.5/4.5 | 60 | 33 % | -2.1 % | -0.034 % | 0.89 | 4.1 % |
| EURUSD | MINUTE_15 | Regel long+short | 1.5/2.0 | 91 | 44 % | -2.1 % | -0.023 % | 0.61 | 2.2 % |
| EURUSD | HOUR | Regel long+short | 1.0/3.0 | 61 | 26 % | -2.1 % | -0.035 % | 0.67 | 2.3 % |
| US100 | MINUTE_15 | Regel long | 2.0/4.0 | 60 | 42 % | -2.1 % | -0.035 % | 0.85 | 4.9 % |
| SILVER | HOUR | KI long+short 60% | 1.5/4.5 | 49 | 37 % | -2.1 % | -0.043 % | 0.95 | 20.2 % |
| GOLD | HOUR | Regel short | 1.5/4.5 | 32 | 34 % | -2.1 % | -0.066 % | 0.86 | 5.6 % |
| EURUSD | MINUTE_15 | KI long+short 55% | 1.5/4.5 | 72 | 39 % | -2.2 % | -0.030 % | 0.58 | 2.7 % |
| BTCUSD | MINUTE_15 | KI long+short 55% | 1.0/3.0 | 87 | 41 % | -2.2 % | -0.025 % | 0.92 | 6.4 % |
| EURUSD | MINUTE_15 | Regel long+short | 1.0/3.0 | 98 | 31 % | -2.2 % | -0.022 % | 0.60 | 2.3 % |
| OIL_CRUDE | MINUTE_15 | KI long+short 60% | 1.5/2.0 | 165 | 47 % | -2.2 % | -0.013 % | 0.96 | 12.8 % |
| DE40 | HOUR_4 | Immer kaufen | 1.5/4.5 | 33 | 27 % | -2.3 % | -0.069 % | 0.90 | 6.4 % |
| EURUSD | HOUR | Regel long+short | 2.0/4.0 | 44 | 34 % | -2.3 % | -0.053 % | 0.64 | 2.7 % |
| BTCUSD | MINUTE_15 | KI long 60% | 1.5/4.5 | 52 | 42 % | -2.3 % | -0.045 % | 0.87 | 8.5 % |
| BTCUSD | MINUTE_15 | KI long+short 55% | 2.0/4.0 | 183 | 43 % | -2.4 % | -0.013 % | 0.97 | 19.2 % |
| US500 | MINUTE_15 | KI long 60% | 1.5/4.5 | 37 | 32 % | -2.4 % | -0.064 % | 0.64 | 4.1 % |
| DE40 | HOUR_4 | KI long+short 55% | 1.5/2.0 | 46 | 41 % | -2.4 % | -0.052 % | 0.90 | 7.5 % |
| GOLD | MINUTE_15 | Regel long+short | 1.0/3.0 | 109 | 33 % | -2.4 % | -0.022 % | 0.85 | 3.3 % |
| US500 | MINUTE_15 | Regel long | 1.5/2.0 | 76 | 42 % | -2.4 % | -0.032 % | 0.75 | 3.2 % |
| EURUSD | HOUR | KI long+short 60% | 2.0/4.0 | 69 | 38 % | -2.4 % | -0.035 % | 0.74 | 3.4 % |
| EURUSD | MINUTE_15 | KI long 60% | 2.0/4.0 | 36 | 36 % | -2.4 % | -0.067 % | 0.30 | 2.5 % |
| DE40 | MINUTE_15 | KI long 55% | 1.5/4.5 | 74 | 34 % | -2.4 % | -0.033 % | 0.81 | 6.7 % |
| OIL_CRUDE | HOUR | Immer kaufen | 1.5/2.0 | 172 | 45 % | -2.5 % | -0.014 % | 0.98 | 23.5 % |
| EURUSD | HOUR_4 | KI long 60% | 1.5/4.5 | 7 | 0 % | -2.5 % | -0.353 % | 0.00 | 2.5 % |
| EURUSD | MINUTE_15 | KI long+short 55% | 1.0/3.0 | 63 | 30 % | -2.5 % | -0.039 % | 0.43 | 2.5 % |
| OIL_CRUDE | HOUR | Regel short | 1.5/2.0 | 31 | 39 % | -2.5 % | -0.081 % | 0.88 | 13.1 % |
| OIL_CRUDE | MINUTE_15 | KI long+short 55% | 1.5/2.0 | 277 | 47 % | -2.5 % | -0.009 % | 0.97 | 15.2 % |
| EURUSD | HOUR | KI long+short 60% | 1.5/2.0 | 117 | 47 % | -2.6 % | -0.023 % | 0.79 | 3.1 % |
| OIL_CRUDE | HOUR | Regel long | 1.0/3.0 | 32 | 25 % | -2.7 % | -0.083 % | 0.86 | 6.0 % |
| EURUSD | HOUR | KI long 60% | 2.0/4.0 | 41 | 34 % | -2.7 % | -0.066 % | 0.59 | 3.1 % |
| US500 | MINUTE_15 | Regel long | 2.0/4.0 | 71 | 39 % | -2.7 % | -0.038 % | 0.75 | 3.9 % |
| DE40 | MINUTE_15 | Regel short | 2.0/4.0 | 55 | 38 % | -2.7 % | -0.049 % | 0.71 | 2.9 % |
| SILVER | HOUR_4 | Regel long | 1.5/2.0 | 6 | 33 % | -2.7 % | -0.454 % | 0.67 | 5.7 % |
| US500 | MINUTE_15 | Regel long+short | 1.5/2.0 | 115 | 43 % | -2.7 % | -0.024 % | 0.80 | 3.7 % |
| DE40 | HOUR_4 | Regel short | 1.5/4.5 | 11 | 18 % | -2.7 % | -0.250 % | 0.64 | 7.5 % |
| EURUSD | MINUTE_15 | KI long+short 60% | 2.0/4.0 | 76 | 37 % | -2.8 % | -0.036 % | 0.53 | 2.9 % |
| US500 | HOUR_4 | KI long 55% | 1.5/2.0 | 31 | 39 % | -2.8 % | -0.089 % | 0.83 | 4.8 % |
| BTCUSD | HOUR_4 | Regel long+short | 1.5/4.5 | 18 | 39 % | -2.8 % | -0.155 % | 0.88 | 15.0 % |
| EURUSD | MINUTE_15 | KI long 60% | 1.5/2.0 | 35 | 23 % | -2.8 % | -0.080 % | 0.16 | 3.0 % |
| BTCUSD | HOUR | KI long+short 55% | 1.5/4.5 | 57 | 40 % | -2.8 % | -0.049 % | 0.94 | 7.8 % |
| GOLD | MINUTE_15 | KI long 60% | 1.5/4.5 | 61 | 44 % | -2.8 % | -0.046 % | 0.76 | 4.7 % |
| OIL_CRUDE | HOUR_4 | KI long 55% | 1.5/4.5 | 17 | 29 % | -2.9 % | -0.168 % | 0.90 | 15.2 % |
| EURUSD | MINUTE_15 | KI long+short 60% | 1.5/4.5 | 54 | 28 % | -2.9 % | -0.054 % | 0.37 | 3.3 % |
| OIL_CRUDE | HOUR | KI long+short 60% | 1.0/3.0 | 25 | 24 % | -2.9 % | -0.116 % | 0.81 | 8.7 % |
| GOLD | MINUTE_15 | KI long+short 60% | 1.5/2.0 | 152 | 47 % | -2.9 % | -0.019 % | 0.90 | 9.6 % |
| DE40 | HOUR | KI long+short 60% | 1.0/3.0 | 27 | 22 % | -3.0 % | -0.109 % | 0.58 | 4.4 % |
| EURUSD | MINUTE_15 | KI long+short 55% | 2.0/4.0 | 113 | 42 % | -3.0 % | -0.026 % | 0.64 | 3.4 % |
| GOLD | MINUTE_15 | Regel short | 1.5/4.5 | 59 | 34 % | -3.0 % | -0.051 % | 0.74 | 4.2 % |
| US500 | HOUR_4 | Immer kaufen | 1.0/3.0 | 50 | 22 % | -3.0 % | -0.060 % | 0.88 | 7.9 % |
| EURUSD | HOUR | KI long+short 55% | 1.5/2.0 | 140 | 47 % | -3.0 % | -0.022 % | 0.79 | 3.6 % |
| DE40 | HOUR | KI long+short 55% | 1.5/2.0 | 137 | 45 % | -3.0 % | -0.022 % | 0.91 | 10.6 % |
| EURUSD | HOUR | Regel long | 1.0/3.0 | 38 | 13 % | -3.1 % | -0.080 % | 0.34 | 3.1 % |
| US100 | MINUTE_15 | Regel long | 1.5/4.5 | 64 | 34 % | -3.1 % | -0.048 % | 0.77 | 5.3 % |
| EURUSD | HOUR_4 | KI long 60% | 1.5/2.0 | 21 | 29 % | -3.1 % | -0.146 % | 0.44 | 3.8 % |
| GOLD | MINUTE_15 | Regel short | 1.0/3.0 | 59 | 27 % | -3.1 % | -0.052 % | 0.69 | 3.1 % |
| US500 | MINUTE_15 | KI long 60% | 1.5/2.0 | 76 | 46 % | -3.1 % | -0.041 % | 0.71 | 5.6 % |
| SILVER | MINUTE_15 | KI long+short 60% | 1.0/3.0 | 82 | 35 % | -3.1 % | -0.038 % | 0.88 | 8.6 % |
| BTCUSD | MINUTE_15 | KI long 60% | 2.0/4.0 | 91 | 48 % | -3.2 % | -0.035 % | 0.92 | 18.7 % |
| SILVER | MINUTE_15 | Regel short | 1.5/4.5 | 62 | 34 % | -3.2 % | -0.051 % | 0.85 | 8.7 % |
| US500 | MINUTE_15 | Regel long | 1.0/3.0 | 77 | 26 % | -3.2 % | -0.041 % | 0.64 | 3.6 % |
| BTCUSD | HOUR | Regel long | 1.5/4.5 | 27 | 30 % | -3.2 % | -0.119 % | 0.83 | 11.9 % |
| OIL_CRUDE | MINUTE_15 | KI long+short 60% | 1.0/3.0 | 52 | 37 % | -3.2 % | -0.062 % | 0.82 | 5.9 % |
| DE40 | HOUR | KI long 60% | 1.0/3.0 | 15 | 13 % | -3.3 % | -0.217 % | 0.29 | 4.2 % |
| GOLD | HOUR_4 | Regel long+short | 1.5/4.5 | 8 | 38 % | -3.3 % | -0.407 % | 0.51 | 4.3 % |
| BTCUSD | HOUR | Regel short | 1.5/2.0 | 33 | 36 % | -3.4 % | -0.102 % | 0.84 | 6.7 % |
| OIL_CRUDE | HOUR | Regel long+short | 1.5/4.5 | 46 | 30 % | -3.4 % | -0.073 % | 0.90 | 13.7 % |
| EURUSD | HOUR_4 | KI long+short 55% | 1.5/4.5 | 18 | 22 % | -3.4 % | -0.188 % | 0.38 | 5.0 % |
| US100 | MINUTE_15 | Regel long | 1.0/3.0 | 64 | 27 % | -3.4 % | -0.053 % | 0.71 | 4.8 % |
| OIL_CRUDE | HOUR | KI long 60% | 1.0/3.0 | 16 | 25 % | -3.4 % | -0.213 % | 0.67 | 7.0 % |
| EURUSD | HOUR_4 | KI long 60% | 2.0/4.0 | 7 | 0 % | -3.4 % | -0.487 % | 0.00 | 3.4 % |
| BTCUSD | MINUTE_15 | KI long+short 55% | 1.5/2.0 | 236 | 44 % | -3.4 % | -0.014 % | 0.95 | 12.2 % |
| BTCUSD | HOUR_4 | KI long 55% | 1.0/3.0 | 7 | 14 % | -3.4 % | -0.493 % | 0.69 | 11.2 % |
| US100 | MINUTE_15 | KI long+short 60% | 1.0/3.0 | 55 | 35 % | -3.5 % | -0.064 % | 0.73 | 6.8 % |
| US500 | MINUTE_15 | Regel long+short | 1.0/3.0 | 125 | 26 % | -3.5 % | -0.028 % | 0.75 | 4.5 % |
| EURUSD | MINUTE_15 | KI long 55% | 2.0/4.0 | 50 | 30 % | -3.5 % | -0.071 % | 0.27 | 3.7 % |
| DE40 | MINUTE_15 | KI long 60% | 1.5/2.0 | 72 | 39 % | -3.5 % | -0.049 % | 0.68 | 5.5 % |
| US100 | MINUTE_15 | Regel long+short | 1.0/3.0 | 103 | 24 % | -3.6 % | -0.035 % | 0.81 | 6.0 % |
| EURUSD | HOUR | Regel long | 2.0/4.0 | 35 | 23 % | -3.6 % | -0.103 % | 0.36 | 3.6 % |
| GOLD | MINUTE_15 | KI long+short 55% | 1.0/3.0 | 103 | 40 % | -3.6 % | -0.035 % | 0.80 | 7.2 % |
| DE40 | HOUR | Immer kaufen | 1.5/4.5 | 118 | 33 % | -3.7 % | -0.031 % | 0.90 | 10.4 % |
| DE40 | HOUR_4 | Immer kaufen | 1.0/3.0 | 54 | 24 % | -3.7 % | -0.068 % | 0.85 | 7.6 % |
| US500 | MINUTE_15 | Regel long | 1.5/4.5 | 76 | 33 % | -3.7 % | -0.049 % | 0.64 | 5.0 % |
| GOLD | HOUR | Regel short | 1.5/2.0 | 33 | 39 % | -3.7 % | -0.113 % | 0.73 | 7.4 % |
| GOLD | MINUTE_15 | Regel long+short | 1.5/4.5 | 96 | 36 % | -3.8 % | -0.039 % | 0.79 | 4.5 % |
| US100 | HOUR | Regel long | 1.0/3.0 | 33 | 24 % | -3.8 % | -0.114 % | 0.69 | 6.9 % |
| GOLD | HOUR | Regel long+short | 1.0/3.0 | 59 | 25 % | -3.8 % | -0.064 % | 0.82 | 5.2 % |
| GOLD | MINUTE_15 | KI long 55% | 1.5/4.5 | 88 | 43 % | -3.9 % | -0.045 % | 0.75 | 7.4 % |
| EURUSD | HOUR | Regel long | 1.5/4.5 | 36 | 17 % | -3.9 % | -0.109 % | 0.26 | 3.9 % |
| US500 | HOUR_4 | Immer kaufen | 1.5/2.0 | 51 | 41 % | -4.0 % | -0.078 % | 0.85 | 9.1 % |
| EURUSD | HOUR_4 | KI long 55% | 1.5/2.0 | 31 | 32 % | -4.0 % | -0.130 % | 0.50 | 4.7 % |
| EURUSD | MINUTE_15 | KI long 55% | 1.5/2.0 | 71 | 32 % | -4.0 % | -0.057 % | 0.31 | 4.2 % |
| BTCUSD | HOUR | KI long 60% | 1.5/4.5 | 21 | 33 % | -4.0 % | -0.192 % | 0.71 | 11.0 % |
| US100 | MINUTE_15 | KI long+short 55% | 1.5/4.5 | 112 | 38 % | -4.1 % | -0.036 % | 0.86 | 10.5 % |
| EURUSD | HOUR | KI long 60% | 1.5/2.0 | 68 | 37 % | -4.1 % | -0.060 % | 0.54 | 4.3 % |
| EURUSD | MINUTE_15 | KI long+short 60% | 1.5/2.0 | 101 | 39 % | -4.1 % | -0.041 % | 0.43 | 4.5 % |
| US100 | HOUR | KI long 60% | 1.5/2.0 | 62 | 42 % | -4.1 % | -0.066 % | 0.87 | 8.0 % |
| GOLD | HOUR_4 | KI long+short 55% | 1.5/2.0 | 40 | 40 % | -4.1 % | -0.103 % | 0.88 | 13.2 % |
| GOLD | MINUTE_15 | KI long+short 55% | 2.0/4.0 | 179 | 45 % | -4.1 % | -0.023 % | 0.89 | 13.2 % |
| EURUSD | HOUR_4 | KI long 55% | 1.5/4.5 | 13 | 8 % | -4.2 % | -0.319 % | 0.09 | 4.2 % |
| GOLD | MINUTE_15 | KI long+short 60% | 1.5/4.5 | 107 | 44 % | -4.2 % | -0.039 % | 0.81 | 9.1 % |
| US500 | HOUR_4 | Immer kaufen | 2.0/4.0 | 27 | 30 % | -4.2 % | -0.155 % | 0.81 | 10.5 % |
| EURUSD | HOUR_4 | KI long+short 60% | 1.5/4.5 | 13 | 8 % | -4.2 % | -0.323 % | 0.07 | 4.5 % |
| GOLD | HOUR | Regel long+short | 1.5/4.5 | 46 | 33 % | -4.2 % | -0.092 % | 0.80 | 5.7 % |
| EURUSD | HOUR_4 | KI long+short 55% | 2.0/4.0 | 16 | 19 % | -4.3 % | -0.267 % | 0.25 | 5.7 % |
| US100 | HOUR_4 | KI long+short 60% | 1.5/4.5 | 16 | 25 % | -4.3 % | -0.267 % | 0.78 | 8.3 % |
| EURUSD | HOUR | KI long+short 55% | 2.0/4.0 | 83 | 37 % | -4.3 % | -0.052 % | 0.64 | 5.6 % |
| GOLD | HOUR | Regel long+short | 2.0/4.0 | 39 | 38 % | -4.4 % | -0.112 % | 0.78 | 7.2 % |
| US100 | MINUTE_15 | KI long 60% | 1.0/3.0 | 30 | 30 % | -4.4 % | -0.146 % | 0.44 | 5.4 % |
| GOLD | HOUR_4 | Regel long+short | 2.0/4.0 | 6 | 33 % | -4.4 % | -0.735 % | 0.16 | 5.0 % |
| BTCUSD | HOUR | Regel long+short | 1.0/3.0 | 55 | 25 % | -4.4 % | -0.080 % | 0.85 | 10.1 % |
| SILVER | HOUR | Regel long+short | 1.5/2.0 | 53 | 40 % | -4.4 % | -0.084 % | 0.88 | 11.8 % |
| OIL_CRUDE | HOUR_4 | Immer kaufen | 1.5/2.0 | 37 | 43 % | -4.5 % | -0.120 % | 0.91 | 20.3 % |
| US500 | HOUR | KI long 55% | 1.5/2.0 | 116 | 44 % | -4.5 % | -0.039 % | 0.87 | 9.5 % |
| DE40 | HOUR_4 | KI long+short 55% | 1.5/4.5 | 17 | 24 % | -4.5 % | -0.265 % | 0.62 | 8.5 % |
| SILVER | HOUR | KI long 55% | 1.0/3.0 | 26 | 23 % | -4.5 % | -0.174 % | 0.70 | 10.4 % |
| SILVER | HOUR | Regel short | 2.0/4.0 | 29 | 34 % | -4.5 % | -0.156 % | 0.85 | 13.4 % |
| BTCUSD | MINUTE_15 | KI long+short 60% | 1.5/2.0 | 147 | 45 % | -4.6 % | -0.031 % | 0.90 | 11.4 % |
| GOLD | HOUR_4 | KI long+short 55% | 1.0/3.0 | 17 | 18 % | -4.6 % | -0.268 % | 0.64 | 5.5 % |
| GOLD | HOUR_4 | KI long 60% | 1.0/3.0 | 6 | 0 % | -4.6 % | -0.765 % | 0.00 | 4.6 % |
| GOLD | HOUR_4 | KI long+short 60% | 2.0/4.0 | 16 | 38 % | -4.6 % | -0.288 % | 0.73 | 10.0 % |
| GOLD | HOUR | Regel short | 2.0/4.0 | 31 | 35 % | -4.7 % | -0.151 % | 0.73 | 7.9 % |
| SILVER | MINUTE_15 | Regel long | 1.0/3.0 | 63 | 27 % | -4.7 % | -0.075 % | 0.73 | 5.4 % |
| SILVER | HOUR | KI long 60% | 1.0/3.0 | 19 | 21 % | -4.7 % | -0.250 % | 0.58 | 7.1 % |
| SILVER | MINUTE_15 | Regel short | 1.5/2.0 | 62 | 39 % | -4.9 % | -0.079 % | 0.76 | 8.7 % |
| US100 | MINUTE_15 | KI long 55% | 1.5/4.5 | 49 | 37 % | -4.9 % | -0.100 % | 0.66 | 7.2 % |
| GOLD | HOUR_4 | Regel long | 2.0/4.0 | 5 | 20 % | -5.0 % | -0.993 % | 0.05 | 5.0 % |
| US500 | HOUR_4 | KI long 60% | 1.5/2.0 | 25 | 32 % | -5.0 % | -0.199 % | 0.67 | 6.5 % |
| US100 | HOUR | Regel long | 2.0/4.0 | 31 | 32 % | -5.1 % | -0.166 % | 0.72 | 11.2 % |
| EURUSD | HOUR | KI long 55% | 1.5/2.0 | 86 | 37 % | -5.1 % | -0.060 % | 0.54 | 5.4 % |
| US100 | MINUTE_15 | KI long+short 60% | 2.0/4.0 | 90 | 39 % | -5.1 % | -0.057 % | 0.79 | 7.8 % |
| EURUSD | HOUR | KI long 55% | 2.0/4.0 | 54 | 28 % | -5.2 % | -0.096 % | 0.42 | 5.6 % |
| SILVER | HOUR_4 | Regel long | 1.5/4.5 | 6 | 33 % | -5.2 % | -0.867 % | 0.38 | 5.7 % |
| EURUSD | MINUTE_15 | KI long+short 55% | 1.5/2.0 | 193 | 45 % | -5.2 % | -0.027 % | 0.57 | 5.5 % |
| DE40 | HOUR | Immer kaufen | 1.0/3.0 | 181 | 27 % | -5.2 % | -0.029 % | 0.88 | 11.3 % |
| EURUSD | HOUR_4 | Immer kaufen | 1.5/2.0 | 54 | 37 % | -5.2 % | -0.097 % | 0.60 | 5.6 % |
| US500 | HOUR | KI long 60% | 1.5/2.0 | 101 | 42 % | -5.3 % | -0.052 % | 0.83 | 10.1 % |
| US100 | HOUR | KI long 55% | 1.0/3.0 | 29 | 17 % | -5.3 % | -0.182 % | 0.64 | 7.2 % |
| DE40 | MINUTE_15 | KI long 55% | 1.5/2.0 | 127 | 42 % | -5.3 % | -0.042 % | 0.72 | 8.4 % |
| OIL_CRUDE | MINUTE_15 | Immer kaufen | 1.0/3.0 | 483 | 30 % | -5.3 % | -0.011 % | 0.96 | 24.2 % |
| GOLD | HOUR_4 | KI long+short 55% | 2.0/4.0 | 19 | 37 % | -5.3 % | -0.282 % | 0.74 | 12.3 % |
| DE40 | HOUR_4 | Immer kaufen | 1.5/2.0 | 49 | 41 % | -5.4 % | -0.110 % | 0.80 | 8.8 % |
| OIL_CRUDE | HOUR_4 | Regel long | 1.5/2.0 | 8 | 38 % | -5.4 % | -0.676 % | 0.61 | 11.0 % |
| US100 | HOUR_4 | Immer kaufen | 1.5/2.0 | 47 | 38 % | -5.4 % | -0.116 % | 0.88 | 16.9 % |
| EURUSD | HOUR_4 | KI long 55% | 2.0/4.0 | 12 | 0 % | -5.5 % | -0.455 % | 0.00 | 5.5 % |
| OIL_CRUDE | HOUR_4 | Immer kaufen | 1.5/4.5 | 22 | 32 % | -5.5 % | -0.249 % | 0.85 | 24.2 % |
| OIL_CRUDE | MINUTE_15 | KI long 55% | 2.0/4.0 | 141 | 46 % | -5.5 % | -0.039 % | 0.90 | 18.1 % |
| OIL_CRUDE | MINUTE_15 | KI long+short 60% | 2.0/4.0 | 107 | 45 % | -5.6 % | -0.052 % | 0.88 | 13.5 % |
| DE40 | MINUTE_15 | KI long+short 55% | 1.5/4.5 | 130 | 35 % | -5.6 % | -0.043 % | 0.74 | 11.3 % |
| DE40 | HOUR | Immer kaufen | 2.0/4.0 | 100 | 38 % | -5.6 % | -0.056 % | 0.85 | 12.7 % |
| OIL_CRUDE | HOUR | Regel short | 2.0/4.0 | 29 | 34 % | -5.6 % | -0.194 % | 0.80 | 18.0 % |
| US100 | MINUTE_15 | KI long 60% | 1.5/2.0 | 58 | 40 % | -5.6 % | -0.097 % | 0.62 | 6.8 % |
| US100 | HOUR_4 | KI long 55% | 1.5/4.5 | 17 | 18 % | -5.7 % | -0.334 % | 0.74 | 11.9 % |
| BTCUSD | MINUTE_15 | Regel long | 1.0/3.0 | 72 | 26 % | -5.7 % | -0.079 % | 0.73 | 10.9 % |
| BTCUSD | HOUR | KI long+short 60% | 2.0/4.0 | 68 | 43 % | -5.7 % | -0.084 % | 0.91 | 22.7 % |
| US100 | MINUTE_15 | KI long 60% | 2.0/4.0 | 45 | 36 % | -5.8 % | -0.128 % | 0.58 | 7.1 % |
| US100 | HOUR | KI long+short 55% | 1.5/2.0 | 137 | 43 % | -5.9 % | -0.043 % | 0.90 | 12.4 % |
| GOLD | HOUR_4 | KI long 60% | 1.5/2.0 | 26 | 35 % | -6.0 % | -0.229 % | 0.72 | 13.4 % |
| SILVER | HOUR | Regel long | 1.0/3.0 | 34 | 21 % | -6.0 % | -0.177 % | 0.72 | 10.7 % |
| GOLD | HOUR | Regel long+short | 1.5/2.0 | 48 | 38 % | -6.0 % | -0.125 % | 0.71 | 7.9 % |
| OIL_CRUDE | MINUTE_15 | Regel short | 1.0/3.0 | 65 | 25 % | -6.0 % | -0.092 % | 0.71 | 7.2 % |
| US500 | MINUTE_15 | KI long 55% | 1.5/2.0 | 142 | 40 % | -6.1 % | -0.043 % | 0.70 | 8.1 % |
| OIL_CRUDE | MINUTE_15 | Regel short | 1.5/2.0 | 65 | 38 % | -6.1 % | -0.094 % | 0.76 | 7.5 % |
| US100 | MINUTE_15 | KI long 60% | 1.5/4.5 | 34 | 35 % | -6.1 % | -0.180 % | 0.45 | 7.5 % |
| OIL_CRUDE | HOUR_4 | Immer kaufen | 1.0/3.0 | 36 | 25 % | -6.2 % | -0.171 % | 0.86 | 21.7 % |
| US500 | MINUTE_15 | KI long+short 55% | 1.5/2.0 | 249 | 42 % | -6.2 % | -0.025 % | 0.82 | 9.4 % |
| US100 | HOUR_4 | KI long+short 55% | 2.0/4.0 | 20 | 35 % | -6.2 % | -0.310 % | 0.76 | 13.8 % |
| US100 | HOUR | Regel long | 1.5/4.5 | 33 | 27 % | -6.2 % | -0.188 % | 0.64 | 10.4 % |
| GOLD | HOUR_4 | KI long 55% | 1.5/2.0 | 30 | 37 % | -6.2 % | -0.208 % | 0.75 | 11.8 % |
| US100 | HOUR_4 | Immer kaufen | 1.0/3.0 | 44 | 20 % | -6.3 % | -0.142 % | 0.83 | 13.3 % |
| DE40 | MINUTE_15 | KI long+short 55% | 2.0/4.0 | 167 | 41 % | -6.3 % | -0.037 % | 0.79 | 10.6 % |
| GOLD | HOUR | KI long+short 60% | 1.0/3.0 | 38 | 24 % | -6.3 % | -0.165 % | 0.57 | 7.9 % |
| SILVER | MINUTE_15 | Regel long+short | 2.0/4.0 | 87 | 32 % | -6.3 % | -0.072 % | 0.82 | 16.0 % |
| US500 | HOUR | KI long+short 60% | 1.0/3.0 | 45 | 24 % | -6.3 % | -0.140 % | 0.53 | 9.3 % |
| OIL_CRUDE | HOUR_4 | KI long 60% | 2.0/4.0 | 16 | 38 % | -6.3 % | -0.394 % | 0.79 | 19.9 % |
| DE40 | MINUTE_15 | KI long+short 55% | 1.5/2.0 | 281 | 45 % | -6.3 % | -0.023 % | 0.84 | 11.0 % |
| US100 | HOUR | Regel long | 1.5/2.0 | 33 | 33 % | -6.3 % | -0.192 % | 0.61 | 9.5 % |
| SILVER | MINUTE_15 | KI long 55% | 1.0/3.0 | 63 | 32 % | -6.4 % | -0.102 % | 0.63 | 9.7 % |
| SILVER | MINUTE_15 | Regel long+short | 1.5/4.5 | 91 | 29 % | -6.7 % | -0.073 % | 0.80 | 12.0 % |
| GOLD | HOUR | Regel long | 1.5/2.0 | 35 | 31 % | -6.7 % | -0.191 % | 0.58 | 6.9 % |
| US100 | HOUR | KI long+short 60% | 1.5/4.5 | 47 | 26 % | -6.7 % | -0.143 % | 0.77 | 13.2 % |
| US500 | HOUR | KI long 60% | 1.0/3.0 | 34 | 21 % | -6.7 % | -0.198 % | 0.43 | 8.3 % |
| DE40 | MINUTE_15 | KI long+short 60% | 2.0/4.0 | 123 | 38 % | -6.8 % | -0.055 % | 0.70 | 11.4 % |
| US500 | HOUR | KI long 55% | 1.0/3.0 | 46 | 24 % | -6.8 % | -0.147 % | 0.55 | 8.3 % |
| US500 | HOUR | KI long+short 60% | 1.5/4.5 | 61 | 33 % | -6.8 % | -0.112 % | 0.69 | 11.1 % |
| BTCUSD | MINUTE_15 | KI long 60% | 1.5/2.0 | 80 | 41 % | -6.8 % | -0.086 % | 0.75 | 9.2 % |
| OIL_CRUDE | MINUTE_15 | Regel short | 1.5/4.5 | 65 | 31 % | -7.1 % | -0.109 % | 0.75 | 7.1 % |
| US500 | HOUR | KI long+short 55% | 2.0/4.0 | 80 | 41 % | -7.1 % | -0.089 % | 0.78 | 13.9 % |
| GOLD | MINUTE_15 | KI long+short 55% | 1.5/4.5 | 154 | 42 % | -7.1 % | -0.046 % | 0.77 | 13.3 % |
| US100 | MINUTE_15 | KI long+short 60% | 1.5/4.5 | 85 | 40 % | -7.1 % | -0.084 % | 0.71 | 10.4 % |
| US500 | HOUR | KI long 55% | 1.5/4.5 | 55 | 29 % | -7.1 % | -0.130 % | 0.67 | 11.4 % |
| DE40 | HOUR | KI long 55% | 1.5/2.0 | 83 | 40 % | -7.2 % | -0.087 % | 0.70 | 9.4 % |
| OIL_CRUDE | HOUR_4 | Regel long | 1.5/4.5 | 8 | 25 % | -7.2 % | -0.904 % | 0.55 | 16.0 % |
| OIL_CRUDE | HOUR | KI long 55% | 2.0/4.0 | 63 | 38 % | -7.3 % | -0.116 % | 0.87 | 18.8 % |
| OIL_CRUDE | HOUR | KI long+short 55% | 1.0/3.0 | 44 | 23 % | -7.4 % | -0.167 % | 0.74 | 15.3 % |
| US100 | HOUR_4 | Immer kaufen | 1.5/4.5 | 28 | 25 % | -7.4 % | -0.265 % | 0.76 | 14.8 % |
| US500 | HOUR | KI long 60% | 1.5/4.5 | 48 | 29 % | -7.5 % | -0.156 % | 0.61 | 11.1 % |
| US500 | HOUR_4 | Immer kaufen | 1.5/4.5 | 36 | 17 % | -7.5 % | -0.208 % | 0.73 | 10.9 % |
| US500 | HOUR | Immer kaufen | 1.5/4.5 | 113 | 29 % | -7.5 % | -0.066 % | 0.81 | 12.9 % |
| DE40 | MINUTE_15 | KI long+short 60% | 1.5/2.0 | 176 | 41 % | -7.6 % | -0.043 % | 0.72 | 9.9 % |
| GOLD | MINUTE_15 | KI long 55% | 1.5/2.0 | 146 | 42 % | -7.8 % | -0.053 % | 0.73 | 12.1 % |
| US100 | HOUR | KI long 60% | 1.5/4.5 | 31 | 23 % | -7.8 % | -0.253 % | 0.65 | 12.1 % |
| GOLD | HOUR_4 | KI long+short 60% | 1.5/2.0 | 34 | 38 % | -7.9 % | -0.231 % | 0.72 | 17.3 % |
| US500 | HOUR_4 | KI long+short 55% | 2.0/4.0 | 21 | 29 % | -7.9 % | -0.375 % | 0.62 | 10.7 % |
| US100 | HOUR | KI long+short 60% | 1.0/3.0 | 34 | 18 % | -7.9 % | -0.232 % | 0.56 | 11.6 % |
| SILVER | HOUR_4 | Regel long | 2.0/4.0 | 6 | 33 % | -7.9 % | -1.315 % | 0.29 | 7.9 % |
| US100 | HOUR_4 | KI long+short 55% | 1.5/4.5 | 19 | 21 % | -7.9 % | -0.417 % | 0.66 | 11.9 % |
| US100 | HOUR | KI long+short 55% | 1.5/4.5 | 65 | 29 % | -7.9 % | -0.122 % | 0.79 | 14.7 % |
| US100 | MINUTE_15 | KI long 55% | 1.0/3.0 | 43 | 26 % | -7.9 % | -0.185 % | 0.34 | 8.8 % |
| GOLD | MINUTE_15 | KI long 55% | 2.0/4.0 | 98 | 40 % | -8.0 % | -0.081 % | 0.63 | 10.8 % |
| BTCUSD | HOUR | Regel long | 1.0/3.0 | 31 | 23 % | -8.0 % | -0.259 % | 0.55 | 11.1 % |
| GOLD | HOUR | Regel long | 2.0/4.0 | 32 | 31 % | -8.0 % | -0.252 % | 0.54 | 8.5 % |
| GOLD | HOUR | KI long+short 55% | 1.0/3.0 | 59 | 24 % | -8.1 % | -0.138 % | 0.63 | 12.4 % |
| US100 | HOUR | KI long+short 60% | 1.5/2.0 | 109 | 39 % | -8.1 % | -0.074 % | 0.83 | 9.9 % |
| OIL_CRUDE | HOUR_4 | Regel long | 2.0/4.0 | 8 | 38 % | -8.1 % | -1.015 % | 0.55 | 16.2 % |
| SILVER | MINUTE_15 | Regel short | 1.0/3.0 | 62 | 24 % | -8.2 % | -0.133 % | 0.57 | 8.2 % |
| GOLD | HOUR | Regel long | 1.0/3.0 | 36 | 14 % | -8.3 % | -0.230 % | 0.42 | 8.3 % |
| EURUSD | HOUR_4 | Immer kaufen | 1.5/4.5 | 29 | 10 % | -8.4 % | -0.288 % | 0.15 | 8.4 % |
| US500 | HOUR | KI long+short 55% | 1.0/3.0 | 65 | 25 % | -8.4 % | -0.129 % | 0.56 | 11.4 % |
| BTCUSD | HOUR_4 | KI long 60% | 1.5/4.5 | 4 | 25 % | -8.4 % | -2.101 % | 0.12 | 8.4 % |
| SILVER | MINUTE_15 | KI long 60% | 1.5/4.5 | 56 | 36 % | -8.4 % | -0.151 % | 0.56 | 11.0 % |
| US500 | HOUR | KI long+short 55% | 1.5/4.5 | 73 | 27 % | -8.5 % | -0.117 % | 0.68 | 13.2 % |
| SILVER | MINUTE_15 | KI long+short 55% | 1.0/3.0 | 117 | 36 % | -8.6 % | -0.073 % | 0.76 | 11.6 % |
| OIL_CRUDE | HOUR | Immer kaufen | 2.0/4.0 | 95 | 39 % | -8.6 % | -0.090 % | 0.90 | 27.7 % |
| BTCUSD | HOUR | Regel long | 2.0/4.0 | 26 | 35 % | -8.6 % | -0.330 % | 0.57 | 12.6 % |
| OIL_CRUDE | MINUTE_15 | Regel short | 2.0/4.0 | 65 | 37 % | -8.6 % | -0.133 % | 0.73 | 8.6 % |
| EURUSD | HOUR_4 | Immer kaufen | 1.0/3.0 | 50 | 12 % | -8.7 % | -0.173 % | 0.30 | 8.8 % |
| SILVER | HOUR | KI long 60% | 1.5/4.5 | 39 | 31 % | -8.7 % | -0.223 % | 0.76 | 20.5 % |
| GOLD | HOUR | KI long 60% | 1.0/3.0 | 15 | 7 % | -8.7 % | -0.583 % | 0.01 | 8.7 % |
| GOLD | HOUR | Regel long | 1.5/4.5 | 35 | 26 % | -8.8 % | -0.251 % | 0.47 | 8.8 % |
| OIL_CRUDE | HOUR | KI long 55% | 1.0/3.0 | 30 | 20 % | -8.9 % | -0.297 % | 0.56 | 14.7 % |
| GOLD | HOUR_4 | KI long+short 60% | 1.0/3.0 | 10 | 0 % | -8.9 % | -0.891 % | 0.00 | 8.9 % |
| SILVER | HOUR_4 | KI long+short 55% | 1.5/2.0 | 41 | 37 % | -8.9 % | -0.218 % | 0.86 | 28.6 % |
| OIL_CRUDE | HOUR | Regel long | 2.0/4.0 | 32 | 28 % | -9.0 % | -0.280 % | 0.70 | 13.4 % |
| US100 | MINUTE_15 | KI long+short 60% | 1.5/2.0 | 145 | 41 % | -9.0 % | -0.062 % | 0.74 | 11.2 % |
| BTCUSD | HOUR | KI long 60% | 2.0/4.0 | 31 | 32 % | -9.1 % | -0.292 % | 0.64 | 14.5 % |
| GOLD | HOUR_4 | KI long 60% | 1.5/4.5 | 10 | 10 % | -9.1 % | -0.908 % | 0.04 | 9.1 % |
| EURUSD | HOUR | Immer kaufen | 2.0/4.0 | 100 | 27 % | -9.1 % | -0.091 % | 0.48 | 9.5 % |
| US500 | HOUR | KI long 55% | 2.0/4.0 | 66 | 36 % | -9.2 % | -0.139 % | 0.68 | 12.2 % |
| US100 | MINUTE_15 | KI long 55% | 1.5/2.0 | 94 | 36 % | -9.3 % | -0.099 % | 0.59 | 11.4 % |
| GOLD | MINUTE_15 | KI long+short 55% | 1.5/2.0 | 236 | 42 % | -9.3 % | -0.040 % | 0.80 | 14.6 % |
| GOLD | HOUR | KI long 55% | 1.5/4.5 | 35 | 26 % | -9.4 % | -0.267 % | 0.59 | 13.3 % |
| EURUSD | HOUR | Immer kaufen | 1.5/4.5 | 118 | 24 % | -9.4 % | -0.079 % | 0.45 | 9.4 % |
| US100 | HOUR_4 | KI long 60% | 2.0/4.0 | 17 | 29 % | -9.4 % | -0.554 % | 0.61 | 15.1 % |
| BTCUSD | MINUTE_15 | KI long+short 55% | 1.5/4.5 | 135 | 37 % | -9.4 % | -0.070 % | 0.83 | 18.1 % |
| OIL_CRUDE | HOUR_4 | Immer kaufen | 2.0/4.0 | 20 | 35 % | -9.5 % | -0.474 % | 0.75 | 27.0 % |
| US100 | HOUR_4 | KI long 55% | 2.0/4.0 | 17 | 29 % | -9.5 % | -0.558 % | 0.61 | 15.1 % |
| US100 | HOUR | KI long 55% | 1.5/2.0 | 87 | 40 % | -9.6 % | -0.110 % | 0.78 | 13.2 % |
| DE40 | HOUR | Immer kaufen | 1.5/2.0 | 183 | 42 % | -9.7 % | -0.053 % | 0.80 | 14.3 % |
| EURUSD | HOUR_4 | Immer kaufen | 2.0/4.0 | 25 | 8 % | -9.8 % | -0.391 % | 0.11 | 9.8 % |
| OIL_CRUDE | HOUR | Regel short | 1.0/3.0 | 32 | 16 % | -9.9 % | -0.310 % | 0.55 | 13.6 % |
| SILVER | HOUR | Regel long+short | 1.5/4.5 | 48 | 27 % | -9.9 % | -0.207 % | 0.76 | 15.8 % |
| US500 | HOUR | KI long 60% | 2.0/4.0 | 59 | 32 % | -10.0 % | -0.170 % | 0.62 | 13.9 % |
| GOLD | HOUR_4 | Immer kaufen | 1.0/3.0 | 46 | 22 % | -10.1 % | -0.219 % | 0.70 | 14.8 % |
| OIL_CRUDE | HOUR_4 | KI long 60% | 1.5/2.0 | 28 | 39 % | -10.1 % | -0.359 % | 0.76 | 17.5 % |
| BTCUSD | HOUR_4 | Regel long | 1.5/2.0 | 11 | 27 % | -10.1 % | -0.920 % | 0.45 | 12.2 % |
| US100 | HOUR | KI long 55% | 1.5/4.5 | 39 | 26 % | -10.2 % | -0.260 % | 0.63 | 13.4 % |
| SILVER | MINUTE_15 | KI long+short 55% | 1.5/4.5 | 146 | 36 % | -10.2 % | -0.070 % | 0.80 | 16.9 % |
| SILVER | HOUR_4 | KI long 60% | 1.0/3.0 | 15 | 13 % | -10.3 % | -0.689 % | 0.46 | 10.3 % |
| US100 | HOUR | KI long 60% | 1.0/3.0 | 26 | 12 % | -10.5 % | -0.403 % | 0.34 | 11.7 % |
| SILVER | MINUTE_15 | Regel long+short | 1.5/2.0 | 93 | 32 % | -10.5 % | -0.113 % | 0.68 | 13.8 % |
| BTCUSD | MINUTE_15 | KI long 55% | 1.5/2.0 | 133 | 40 % | -10.5 % | -0.079 % | 0.78 | 12.9 % |
| OIL_CRUDE | HOUR_4 | Regel long | 1.0/3.0 | 9 | 11 % | -10.6 % | -1.174 % | 0.25 | 14.0 % |
| DE40 | MINUTE_15 | Immer kaufen | 2.0/4.0 | 299 | 39 % | -10.6 % | -0.035 % | 0.79 | 14.5 % |
| SILVER | HOUR_4 | Immer kaufen | 1.0/3.0 | 46 | 20 % | -10.7 % | -0.232 % | 0.83 | 28.4 % |
| OIL_CRUDE | HOUR | Regel long+short | 2.0/4.0 | 40 | 32 % | -10.7 % | -0.266 % | 0.71 | 18.9 % |
| US100 | MINUTE_15 | KI long+short 55% | 1.0/3.0 | 91 | 29 % | -10.8 % | -0.119 % | 0.51 | 13.7 % |
| BTCUSD | MINUTE_15 | KI long 55% | 1.5/4.5 | 84 | 38 % | -10.9 % | -0.130 % | 0.70 | 18.8 % |
| US500 | HOUR | Immer kaufen | 1.5/2.0 | 163 | 40 % | -11.0 % | -0.067 % | 0.76 | 14.9 % |
| EURUSD | HOUR | Immer kaufen | 1.0/3.0 | 184 | 21 % | -11.0 % | -0.060 % | 0.48 | 11.2 % |
| BTCUSD | HOUR_4 | KI long 60% | 2.0/4.0 | 8 | 38 % | -11.0 % | -1.377 % | 0.35 | 16.7 % |
| US100 | HOUR_4 | KI long+short 60% | 2.0/4.0 | 18 | 28 % | -11.1 % | -0.614 % | 0.58 | 16.7 % |
| US100 | HOUR | KI long 60% | 2.0/4.0 | 37 | 32 % | -11.1 % | -0.299 % | 0.62 | 15.8 % |
| US500 | HOUR | Immer kaufen | 2.0/4.0 | 103 | 34 % | -11.1 % | -0.108 % | 0.74 | 14.9 % |
| GOLD | HOUR_4 | KI long 60% | 2.0/4.0 | 12 | 25 % | -11.1 % | -0.926 % | 0.25 | 11.1 % |
| SILVER | HOUR | Regel long | 1.5/2.0 | 33 | 27 % | -11.2 % | -0.339 % | 0.60 | 13.1 % |
| SILVER | MINUTE_15 | Regel long+short | 1.0/3.0 | 104 | 24 % | -11.2 % | -0.108 % | 0.63 | 11.8 % |
| EURUSD | HOUR | Immer kaufen | 1.5/2.0 | 172 | 35 % | -11.2 % | -0.065 % | 0.49 | 11.4 % |
| GOLD | HOUR | KI long 55% | 1.0/3.0 | 20 | 5 % | -11.2 % | -0.562 % | 0.01 | 11.2 % |
| DE40 | MINUTE_15 | Immer kaufen | 1.5/4.5 | 342 | 32 % | -11.5 % | -0.034 % | 0.79 | 15.5 % |
| GOLD | HOUR_4 | Immer kaufen | 1.5/2.0 | 41 | 34 % | -11.6 % | -0.284 % | 0.69 | 13.1 % |
| SILVER | MINUTE_15 | KI long+short 55% | 1.5/2.0 | 247 | 43 % | -11.7 % | -0.047 % | 0.86 | 19.0 % |
| GOLD | HOUR | KI long+short 60% | 1.5/2.0 | 122 | 42 % | -11.7 % | -0.096 % | 0.77 | 13.9 % |
| SILVER | MINUTE_15 | KI long+short 60% | 2.0/4.0 | 132 | 44 % | -11.9 % | -0.090 % | 0.76 | 16.8 % |
| GOLD | HOUR | KI long 60% | 1.5/4.5 | 34 | 21 % | -12.0 % | -0.353 % | 0.48 | 13.5 % |
| SILVER | MINUTE_15 | KI long 55% | 1.5/4.5 | 74 | 31 % | -12.0 % | -0.162 % | 0.50 | 14.3 % |
| GOLD | HOUR_4 | KI long 55% | 2.0/4.0 | 14 | 29 % | -12.2 % | -0.868 % | 0.26 | 12.7 % |
| OIL_CRUDE | HOUR | KI long 60% | 1.5/2.0 | 82 | 40 % | -12.2 % | -0.149 % | 0.80 | 21.9 % |
| US500 | HOUR | Immer kaufen | 1.0/3.0 | 177 | 24 % | -12.2 % | -0.069 % | 0.73 | 16.9 % |
| US100 | MINUTE_15 | KI long+short 55% | 2.0/4.0 | 155 | 40 % | -12.2 % | -0.079 % | 0.72 | 16.0 % |
| OIL_CRUDE | HOUR | KI long 55% | 1.5/2.0 | 102 | 41 % | -12.3 % | -0.120 % | 0.84 | 18.5 % |
| SILVER | HOUR_4 | KI long+short 60% | 1.0/3.0 | 16 | 12 % | -12.3 % | -0.770 % | 0.41 | 12.3 % |
| BTCUSD | HOUR_4 | Regel long | 1.0/3.0 | 11 | 9 % | -12.4 % | -1.126 % | 0.20 | 15.5 % |
| GOLD | HOUR | KI long 60% | 1.5/2.0 | 47 | 32 % | -12.4 % | -0.264 % | 0.51 | 14.0 % |
| OIL_CRUDE | MINUTE_15 | Immer kaufen | 2.0/4.0 | 312 | 41 % | -12.5 % | -0.040 % | 0.91 | 24.8 % |
| BTCUSD | HOUR | KI long 60% | 1.5/2.0 | 40 | 35 % | -12.7 % | -0.317 % | 0.57 | 16.6 % |
| SILVER | HOUR_4 | Regel long | 1.0/3.0 | 8 | 0 % | -12.8 % | -1.605 % | 0.00 | 12.8 % |
| BTCUSD | MINUTE_15 | Regel long | 1.5/2.0 | 69 | 33 % | -13.1 % | -0.190 % | 0.52 | 16.5 % |
| OIL_CRUDE | HOUR_4 | KI long 55% | 2.0/4.0 | 18 | 33 % | -13.1 % | -0.728 % | 0.64 | 22.7 % |
| OIL_CRUDE | MINUTE_15 | KI long+short 55% | 2.0/4.0 | 165 | 42 % | -13.1 % | -0.080 % | 0.81 | 23.4 % |
| US100 | HOUR | Immer kaufen | 1.5/4.5 | 119 | 29 % | -13.2 % | -0.111 % | 0.80 | 20.6 % |
| SILVER | MINUTE_15 | KI long+short 60% | 1.5/4.5 | 107 | 38 % | -13.4 % | -0.125 % | 0.67 | 17.0 % |
| DE40 | MINUTE_15 | Immer kaufen | 1.5/2.0 | 447 | 43 % | -13.4 % | -0.030 % | 0.79 | 16.6 % |
| BTCUSD | HOUR_4 | KI long 55% | 2.0/4.0 | 10 | 30 % | -13.4 % | -1.342 % | 0.39 | 18.2 % |
| BTCUSD | HOUR | KI long 55% | 1.5/4.5 | 32 | 28 % | -13.6 % | -0.424 % | 0.46 | 16.2 % |
| DE40 | MINUTE_15 | Immer kaufen | 1.0/3.0 | 458 | 29 % | -13.6 % | -0.030 % | 0.77 | 16.1 % |
| EURUSD | MINUTE_15 | Immer kaufen | 2.0/4.0 | 305 | 32 % | -13.7 % | -0.045 % | 0.43 | 14.0 % |
| BTCUSD | HOUR_4 | KI long 60% | 1.5/2.0 | 17 | 29 % | -13.7 % | -0.805 % | 0.49 | 20.9 % |
| OIL_CRUDE | HOUR | Immer kaufen | 1.5/4.5 | 107 | 31 % | -13.7 % | -0.128 % | 0.85 | 33.0 % |
| SILVER | HOUR_4 | KI long+short 55% | 1.5/4.5 | 25 | 20 % | -13.7 % | -0.549 % | 0.70 | 26.5 % |
| US100 | HOUR_4 | Immer kaufen | 2.0/4.0 | 27 | 26 % | -14.1 % | -0.523 % | 0.60 | 22.0 % |
| SILVER | HOUR | Regel long | 2.0/4.0 | 31 | 26 % | -14.2 % | -0.457 % | 0.58 | 16.7 % |
| BTCUSD | MINUTE_15 | Regel long | 2.0/4.0 | 66 | 32 % | -14.4 % | -0.218 % | 0.56 | 20.1 % |
| BTCUSD | MINUTE_15 | Regel long | 1.5/4.5 | 69 | 26 % | -14.7 % | -0.213 % | 0.50 | 18.4 % |
| OIL_CRUDE | MINUTE_15 | Immer kaufen | 1.5/2.0 | 474 | 44 % | -14.7 % | -0.031 % | 0.91 | 28.6 % |
| BTCUSD | HOUR | KI long 55% | 2.0/4.0 | 42 | 31 % | -14.9 % | -0.354 % | 0.58 | 22.2 % |
| SILVER | MINUTE_15 | KI long 60% | 2.0/4.0 | 65 | 37 % | -14.9 % | -0.229 % | 0.38 | 17.4 % |
| GOLD | HOUR_4 | KI long 55% | 1.5/4.5 | 14 | 7 % | -14.9 % | -1.062 % | 0.03 | 14.9 % |
| US100 | HOUR | KI long+short 55% | 2.0/4.0 | 71 | 32 % | -14.9 % | -0.210 % | 0.69 | 17.6 % |
| GOLD | HOUR_4 | Immer kaufen | 1.5/4.5 | 29 | 21 % | -15.0 % | -0.517 % | 0.52 | 15.0 % |
| US500 | MINUTE_15 | Immer kaufen | 2.0/4.0 | 324 | 36 % | -15.1 % | -0.047 % | 0.72 | 20.0 % |
| GOLD | HOUR | KI long+short 55% | 1.5/2.0 | 144 | 41 % | -15.1 % | -0.105 % | 0.75 | 19.7 % |
| GOLD | HOUR_4 | Immer kaufen | 2.0/4.0 | 23 | 26 % | -15.1 % | -0.658 % | 0.45 | 18.8 % |
| OIL_CRUDE | MINUTE_15 | Immer kaufen | 1.5/4.5 | 360 | 35 % | -15.2 % | -0.042 % | 0.89 | 28.9 % |
| OIL_CRUDE | HOUR | Regel long+short | 1.0/3.0 | 55 | 18 % | -15.2 % | -0.276 % | 0.58 | 18.0 % |
| US500 | MINUTE_15 | Immer kaufen | 1.5/4.5 | 364 | 32 % | -15.3 % | -0.042 % | 0.72 | 19.0 % |
| SILVER | HOUR | KI long 60% | 1.5/2.0 | 67 | 34 % | -15.3 % | -0.229 % | 0.72 | 26.3 % |
| US100 | MINUTE_15 | KI long 55% | 2.0/4.0 | 79 | 33 % | -15.3 % | -0.194 % | 0.45 | 16.5 % |
| GOLD | HOUR_4 | KI long+short 60% | 1.5/4.5 | 14 | 7 % | -15.6 % | -1.111 % | 0.03 | 15.6 % |
| BTCUSD | HOUR | KI long 55% | 1.5/2.0 | 58 | 36 % | -15.7 % | -0.271 % | 0.63 | 20.6 % |
| SILVER | HOUR | Regel long | 1.5/4.5 | 33 | 18 % | -15.7 % | -0.476 % | 0.49 | 16.4 % |
| US500 | MINUTE_15 | Immer kaufen | 1.0/3.0 | 497 | 28 % | -15.8 % | -0.032 % | 0.73 | 19.2 % |
| SILVER | MINUTE_15 | KI long 55% | 2.0/4.0 | 93 | 35 % | -15.8 % | -0.170 % | 0.55 | 20.7 % |
| GOLD | HOUR | KI long 55% | 1.5/2.0 | 66 | 32 % | -15.9 % | -0.240 % | 0.54 | 17.5 % |
| BTCUSD | HOUR_4 | Regel long+short | 2.0/4.0 | 16 | 38 % | -15.9 % | -0.994 % | 0.39 | 21.9 % |
| OIL_CRUDE | HOUR | KI long+short 55% | 2.0/4.0 | 79 | 37 % | -16.8 % | -0.212 % | 0.78 | 20.7 % |
| SILVER | HOUR | KI long 55% | 1.5/4.5 | 48 | 27 % | -16.8 % | -0.351 % | 0.65 | 20.0 % |
| US100 | HOUR | Immer kaufen | 1.0/3.0 | 189 | 23 % | -17.1 % | -0.090 % | 0.78 | 23.5 % |
| OIL_CRUDE | HOUR | KI long+short 60% | 1.5/2.0 | 121 | 40 % | -17.1 % | -0.142 % | 0.80 | 25.3 % |
| OIL_CRUDE | HOUR_4 | KI long 55% | 1.5/2.0 | 35 | 37 % | -17.2 % | -0.490 % | 0.69 | 24.6 % |
| US100 | HOUR | KI long 55% | 2.0/4.0 | 50 | 32 % | -17.2 % | -0.344 % | 0.56 | 19.7 % |
| SILVER | HOUR_4 | KI long 55% | 1.5/2.0 | 35 | 31 % | -17.3 % | -0.493 % | 0.70 | 29.8 % |
| US100 | MINUTE_15 | KI long+short 55% | 1.5/2.0 | 245 | 39 % | -17.3 % | -0.071 % | 0.69 | 23.2 % |
| EURUSD | MINUTE_15 | Immer kaufen | 1.5/4.5 | 358 | 25 % | -17.3 % | -0.048 % | 0.37 | 17.3 % |
| US100 | HOUR | Immer kaufen | 2.0/4.0 | 106 | 35 % | -17.5 % | -0.165 % | 0.75 | 25.1 % |
| SILVER | HOUR | Regel long+short | 2.0/4.0 | 40 | 32 % | -17.8 % | -0.446 % | 0.58 | 22.3 % |
| BTCUSD | HOUR_4 | KI long 55% | 1.5/2.0 | 22 | 32 % | -17.9 % | -0.812 % | 0.50 | 28.1 % |
| BTCUSD | HOUR_4 | KI long 55% | 1.5/4.5 | 7 | 14 % | -18.0 % | -2.574 % | 0.08 | 18.0 % |
| BTCUSD | MINUTE_15 | KI long 55% | 2.0/4.0 | 138 | 41 % | -18.1 % | -0.132 % | 0.72 | 34.2 % |
| OIL_CRUDE | HOUR_4 | KI long+short 55% | 1.5/4.5 | 20 | 20 % | -18.4 % | -0.922 % | 0.54 | 23.9 % |
| EURUSD | MINUTE_15 | Immer kaufen | 1.0/3.0 | 488 | 24 % | -19.0 % | -0.039 % | 0.40 | 19.0 % |
| SILVER | MINUTE_15 | KI long 55% | 1.5/2.0 | 125 | 35 % | -19.0 % | -0.152 % | 0.57 | 21.5 % |
| EURUSD | MINUTE_15 | Immer kaufen | 1.5/2.0 | 458 | 35 % | -19.0 % | -0.042 % | 0.40 | 19.2 % |
| SILVER | HOUR_4 | KI long 55% | 1.0/3.0 | 21 | 10 % | -19.3 % | -0.920 % | 0.31 | 19.3 % |
| SILVER | HOUR | KI long 55% | 1.5/2.0 | 90 | 34 % | -19.6 % | -0.217 % | 0.73 | 32.2 % |
| US100 | MINUTE_15 | Immer kaufen | 1.5/4.5 | 356 | 32 % | -19.6 % | -0.055 % | 0.76 | 26.4 % |
| GOLD | HOUR_4 | KI long+short 55% | 1.5/4.5 | 19 | 11 % | -20.0 % | -1.052 % | 0.12 | 22.3 % |
| GOLD | MINUTE_15 | Immer kaufen | 2.0/4.0 | 294 | 36 % | -20.1 % | -0.068 % | 0.70 | 25.1 % |
| SILVER | HOUR | KI long 60% | 2.0/4.0 | 48 | 29 % | -20.2 % | -0.421 % | 0.63 | 25.9 % |
| US500 | MINUTE_15 | Immer kaufen | 1.5/2.0 | 482 | 41 % | -20.5 % | -0.042 % | 0.68 | 23.1 % |
| US100 | HOUR | Immer kaufen | 1.5/2.0 | 158 | 39 % | -20.6 % | -0.131 % | 0.72 | 25.3 % |
| GOLD | HOUR | Immer kaufen | 1.0/3.0 | 180 | 22 % | -20.7 % | -0.115 % | 0.69 | 23.2 % |
| OIL_CRUDE | HOUR | KI long 60% | 1.5/4.5 | 34 | 18 % | -21.3 % | -0.625 % | 0.35 | 22.4 % |
| BTCUSD | HOUR_4 | Regel long | 1.5/4.5 | 11 | 9 % | -21.3 % | -1.936 % | 0.08 | 23.0 % |
| US100 | MINUTE_15 | Immer kaufen | 2.0/4.0 | 312 | 36 % | -22.2 % | -0.071 % | 0.72 | 29.3 % |
| SILVER | HOUR_4 | KI long 55% | 2.0/4.0 | 23 | 22 % | -22.5 % | -0.980 % | 0.58 | 39.5 % |
| OIL_CRUDE | HOUR_4 | KI long+short 60% | 1.5/2.0 | 33 | 33 % | -23.2 % | -0.703 % | 0.57 | 30.6 % |
| SILVER | HOUR_4 | KI long+short 55% | 1.0/3.0 | 23 | 9 % | -23.4 % | -1.018 % | 0.27 | 23.4 % |
| OIL_CRUDE | HOUR | KI long+short 55% | 1.5/4.5 | 62 | 27 % | -23.7 % | -0.382 % | 0.57 | 28.1 % |
| OIL_CRUDE | HOUR | KI long 60% | 2.0/4.0 | 54 | 31 % | -23.9 % | -0.442 % | 0.56 | 30.2 % |
| SILVER | HOUR_4 | KI long+short 60% | 1.5/4.5 | 24 | 17 % | -24.0 % | -1.001 % | 0.49 | 27.6 % |
| SILVER | HOUR_4 | KI long+short 60% | 2.0/4.0 | 23 | 22 % | -24.2 % | -1.053 % | 0.53 | 28.2 % |
| BTCUSD | HOUR_4 | Regel long | 2.0/4.0 | 10 | 10 % | -24.3 % | -2.428 % | 0.07 | 26.0 % |
| GOLD | MINUTE_15 | Immer kaufen | 1.5/4.5 | 334 | 31 % | -24.6 % | -0.074 % | 0.66 | 29.1 % |
| OIL_CRUDE | HOUR | KI long+short 60% | 1.5/4.5 | 50 | 22 % | -24.6 % | -0.493 % | 0.45 | 29.3 % |
| SILVER | HOUR_4 | KI long 60% | 1.5/4.5 | 22 | 14 % | -25.0 % | -1.136 % | 0.44 | 27.5 % |
| OIL_CRUDE | HOUR | KI long 55% | 1.5/4.5 | 47 | 23 % | -25.9 % | -0.551 % | 0.42 | 30.7 % |
| GOLD | HOUR | Immer kaufen | 1.5/4.5 | 130 | 24 % | -26.2 % | -0.201 % | 0.61 | 26.8 % |
| GOLD | HOUR | Immer kaufen | 2.0/4.0 | 107 | 31 % | -27.0 % | -0.252 % | 0.59 | 27.2 % |
| GOLD | MINUTE_15 | Immer kaufen | 1.0/3.0 | 440 | 26 % | -27.1 % | -0.062 % | 0.65 | 28.8 % |
| US100 | MINUTE_15 | Immer kaufen | 1.0/3.0 | 487 | 26 % | -27.1 % | -0.056 % | 0.69 | 32.0 % |
| SILVER | HOUR_4 | KI long+short 60% | 1.5/2.0 | 37 | 30 % | -27.3 % | -0.739 % | 0.57 | 32.6 % |
| US100 | MINUTE_15 | Immer kaufen | 1.5/2.0 | 443 | 39 % | -27.5 % | -0.062 % | 0.70 | 32.3 % |
| SILVER | HOUR_4 | KI long 55% | 1.5/4.5 | 23 | 13 % | -27.9 % | -1.214 % | 0.42 | 30.4 % |
| SILVER | HOUR_4 | KI long 60% | 1.5/2.0 | 31 | 26 % | -29.2 % | -0.943 % | 0.48 | 31.3 % |
| SILVER | HOUR_4 | KI long+short 55% | 2.0/4.0 | 25 | 20 % | -30.8 % | -1.231 % | 0.47 | 34.7 % |
| OIL_CRUDE | HOUR | KI long+short 55% | 1.5/2.0 | 147 | 37 % | -31.0 % | -0.211 % | 0.72 | 34.6 % |
| GOLD | MINUTE_15 | Immer kaufen | 1.5/2.0 | 392 | 36 % | -31.1 % | -0.079 % | 0.62 | 32.0 % |
| GOLD | HOUR | Immer kaufen | 1.5/2.0 | 174 | 32 % | -31.5 % | -0.181 % | 0.62 | 32.4 % |
| SILVER | MINUTE_15 | Immer kaufen | 1.0/3.0 | 429 | 28 % | -32.1 % | -0.075 % | 0.75 | 37.3 % |
| OIL_CRUDE | HOUR | KI long+short 60% | 2.0/4.0 | 72 | 32 % | -32.2 % | -0.447 % | 0.57 | 37.1 % |
| SILVER | HOUR | KI long 55% | 2.0/4.0 | 62 | 29 % | -32.5 % | -0.525 % | 0.54 | 33.3 % |
| SILVER | HOUR_4 | KI long 60% | 2.0/4.0 | 22 | 18 % | -33.2 % | -1.510 % | 0.37 | 33.5 % |
| SILVER | MINUTE_15 | Immer kaufen | 2.0/4.0 | 277 | 36 % | -34.4 % | -0.124 % | 0.69 | 43.4 % |
| SILVER | HOUR_4 | Immer kaufen | 1.5/2.0 | 47 | 30 % | -35.0 % | -0.745 % | 0.58 | 38.3 % |
| BTCUSD | MINUTE_15 | Immer kaufen | 1.5/2.0 | 444 | 40 % | -35.9 % | -0.081 % | 0.77 | 49.4 % |
| OIL_CRUDE | HOUR_4 | KI long+short 55% | 1.5/2.0 | 38 | 29 % | -36.2 % | -0.952 % | 0.46 | 43.6 % |
| SILVER | HOUR_4 | Immer kaufen | 2.0/4.0 | 24 | 17 % | -37.6 % | -1.566 % | 0.34 | 37.6 % |
| SILVER | MINUTE_15 | Immer kaufen | 1.5/4.5 | 322 | 31 % | -38.3 % | -0.119 % | 0.67 | 45.1 % |
| SILVER | HOUR_4 | Immer kaufen | 1.5/4.5 | 31 | 16 % | -40.5 % | -1.305 % | 0.39 | 46.0 % |
| SILVER | MINUTE_15 | Immer kaufen | 1.5/2.0 | 382 | 38 % | -43.2 % | -0.113 % | 0.68 | 43.9 % |
| BTCUSD | MINUTE_15 | Immer kaufen | 2.0/4.0 | 312 | 36 % | -43.2 % | -0.139 % | 0.68 | 55.6 % |
| SILVER | HOUR | Immer kaufen | 1.5/2.0 | 176 | 34 % | -43.5 % | -0.247 % | 0.71 | 49.8 % |
| SILVER | HOUR | Immer kaufen | 1.0/3.0 | 193 | 20 % | -45.8 % | -0.237 % | 0.67 | 51.8 % |
| SILVER | HOUR | Immer kaufen | 1.5/4.5 | 126 | 24 % | -46.8 % | -0.371 % | 0.61 | 52.8 % |
| BTCUSD | MINUTE_15 | Immer kaufen | 1.0/3.0 | 487 | 26 % | -48.6 % | -0.100 % | 0.68 | 60.4 % |
| BTCUSD | HOUR_4 | Immer kaufen | 1.5/2.0 | 53 | 26 % | -48.8 % | -0.920 % | 0.45 | 56.3 % |
| BTCUSD | HOUR | Immer kaufen | 1.0/3.0 | 200 | 24 % | -49.0 % | -0.245 % | 0.62 | 57.2 % |
| BTCUSD | MINUTE_15 | Immer kaufen | 1.5/4.5 | 359 | 31 % | -49.7 % | -0.138 % | 0.65 | 60.6 % |
| BTCUSD | HOUR_4 | Immer kaufen | 1.5/4.5 | 39 | 18 % | -55.6 % | -1.427 % | 0.26 | 61.0 % |
| SILVER | HOUR | Immer kaufen | 2.0/4.0 | 111 | 28 % | -57.0 % | -0.513 % | 0.56 | 58.3 % |
| BTCUSD | HOUR_4 | Immer kaufen | 2.0/4.0 | 31 | 19 % | -59.3 % | -1.912 % | 0.25 | 63.8 % |
| BTCUSD | HOUR | Immer kaufen | 2.0/4.0 | 120 | 30 % | -59.3 % | -0.495 % | 0.52 | 67.7 % |
| BTCUSD | HOUR | Immer kaufen | 1.5/2.0 | 187 | 34 % | -60.3 % | -0.322 % | 0.61 | 68.2 % |
| BTCUSD | HOUR_4 | Immer kaufen | 1.0/3.0 | 58 | 14 % | -61.0 % | -1.053 % | 0.29 | 64.1 % |
| BTCUSD | HOUR | Immer kaufen | 1.5/4.5 | 140 | 23 % | -63.5 % | -0.454 % | 0.50 | 66.9 % |

</details>