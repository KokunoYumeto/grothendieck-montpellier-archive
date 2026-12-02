# How the run worked: Q91_16_91_122

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q91_16_91_122

Page: cote 91, scan 122. Written by tools/done.py from out/progress.log, 2026-12-02 13:23:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 7 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 7 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 9 |
| low | 2 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 16 |
| kept, on a close-up | 2 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:05:55 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=25
2026-12-02 13:07:22 UTC  CROP  P01 P01_c01.jpg scan_box=398,49,555,106 size=700x254
2026-12-02 13:07:23 UTC  CROP  P02 P02_c01.jpg scan_box=710,62,949,123 size=700x179
2026-12-02 13:07:23 UTC  CROP  P03 P03_c01.jpg scan_box=979,17,1210,108 size=700x276
2026-12-02 13:07:23 UTC  CROP  P04 P04_c01.jpg scan_box=1005,67,1142,122 size=700x281
2026-12-02 13:07:23 UTC  CROP  P05 P05_c01.jpg scan_box=908,151,1229,235 size=700x183
2026-12-02 13:07:24 UTC  CROP  P09 P09_c01.jpg scan_box=280,746,363,803 size=700x481
2026-12-02 13:07:24 UTC  CROP  P10 P10_c01.jpg scan_box=917,695,1596,787 size=700x95
2026-12-02 13:07:24 UTC  CROP  P10 P10_c02.jpg scan_box=1210,782,1643,857 size=700x121
2026-12-02 13:07:24 UTC  CROP  P11 P11_c01.jpg scan_box=290,909,406,967 size=700x350
2026-12-02 13:07:25 UTC  CROP  P12 P12_c01.jpg scan_box=923,900,1023,989 size=700x623
2026-12-02 13:07:25 UTC  CROP  P13 P13_c01.jpg scan_box=1313,895,1408,971 size=700x560
2026-12-02 13:07:25 UTC  CROP  P18 P18_c01.jpg scan_box=633,1167,925,1251 size=700x201
2026-12-02 13:07:26 UTC  CROP  P19 P19_c01.jpg scan_box=1103,1151,1641,1251 size=700x130
2026-12-02 13:07:26 UTC  CROP  P19 P19_c02.jpg scan_box=300,1255,767,1341 size=700x129
2026-12-02 13:07:26 UTC  CROP  P20 P20_c01.jpg scan_box=1254,1256,1573,1315 size=700x129
2026-12-02 13:07:26 UTC  CROP  P22 P22_c01.jpg scan_box=1334,1463,1451,1539 size=700x455
2026-12-02 13:07:26 UTC  CROP  P23 P23_c01.jpg scan_box=1044,1513,1204,1632 size=700x521
2026-12-02 13:07:27 UTC  CROP  P24 P24_c01.jpg scan_box=1248,1561,1517,1630 size=700x180
2026-12-02 13:07:27 UTC  CROP  P25 P25_c01.jpg scan_box=600,1652,1115,1734 size=700x111
2026-12-02 13:09:24 UTC  READINGS  places=18 letters=31 seen_sha256=6e1321572a698b1f9c38e37111e761b597ee15518166b56f832a29b77b3631b0
2026-12-02 13:18:29 UTC  CROP  P10 P10_c03.jpg scan_box=763,784,858,845 size=700x449
2026-12-02 13:18:29 UTC  CROP  X01 X01_c01.jpg scan_box=1016,1539,1351,1625 size=700x180 on=G05
2026-12-02 13:21:02 UTC  APPLY  places=18 changed=16 page_sha256=8a5b96e8bfd0a169a2ea941ef7a44c1e0f3c1107c8f0498df6a4b63fc0b03331 answers_sha256=1577a1abd6f6a0a2e8e2ceab49d2c8a4d5b1a340d289df1f5ac028e870303147 unknown_commands=0
2026-12-02 13:21:02 UTC  DONE  all conditions hold
2026-12-02 13:23:02 UTC  DONE  all conditions hold
```
