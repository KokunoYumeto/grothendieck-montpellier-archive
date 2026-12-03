# How the run worked: Q156x9_09_156-9_042

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_09_156-9_042

Page: cote 156-9, scan 42. Written by tools/done.py from out/progress.log, 2026-12-03 15:19:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 5 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 8 |
| SKELETON | 4 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 12 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:09:39 UTC  PLACES  places=18 pictures=6 his=0 placed_by_map=19
2026-12-03 15:11:32 UTC  CROP  P01 P01_c01.jpg scan_box=348,83,685,186 size=700x214
2026-12-03 15:11:32 UTC  CROP  P02 P02_c01.jpg scan_box=1483,169,1576,258 size=700x670
2026-12-03 15:11:32 UTC  CROP  P03 P03_c01.jpg scan_box=653,381,922,475 size=700x245
2026-12-03 15:11:32 UTC  CROP  P04 P04_c01.jpg scan_box=1138,356,1212,469 size=458x700
2026-12-03 15:11:33 UTC  CROP  P05 P05_c01.jpg scan_box=1470,482,1678,582 size=700x337
2026-12-03 15:11:33 UTC  CROP  P06 P06_c01.jpg scan_box=282,593,425,676 size=700x406 on=G02
2026-12-03 15:11:33 UTC  CROP  P07 P07_c01.jpg scan_box=967,671,1102,773 size=700x529
2026-12-03 15:11:33 UTC  CROP  P08 P08_c01.jpg scan_box=1397,673,1531,766 size=700x486
2026-12-03 15:11:33 UTC  CROP  P09 P09_c01.jpg scan_box=473,803,545,911 size=467x700
2026-12-03 15:11:34 UTC  CROP  P10 P10_c01.jpg scan_box=739,984,1127,1098 size=700x206
2026-12-03 15:11:34 UTC  CROP  P11 P11_c01.jpg scan_box=438,1131,565,1223 size=700x507
2026-12-03 15:11:34 UTC  CROP  P12 P12_c01.jpg scan_box=800,1259,1100,1353 size=700x219
2026-12-03 15:11:34 UTC  CROP  P12 P12_c02.jpg scan_box=1209,1257,1424,1365 size=700x352
2026-12-03 15:11:34 UTC  CROP  P13 P13_c01.jpg scan_box=773,1671,1048,1806 size=700x344
2026-12-03 15:11:35 UTC  CROP  P16 P16_c01.jpg scan_box=359,2024,453,2126 size=645x700
2026-12-03 15:11:35 UTC  CROP  P17 P17_c01.jpg scan_box=615,2005,742,2135 size=684x700
2026-12-03 15:11:35 UTC  CROP  P20 P20_c01.jpg scan_box=21,1634,550,2170 size=691x700 on=G06
2026-12-03 15:11:35 UTC  CROP  P20 P20_c02.jpg scan_box=597,1201,921,1448 size=700x534 on=G03
2026-12-03 15:11:36 UTC  CROP  P21 P21_c01.jpg scan_box=14,1929,445,2345 size=700x676 on=G06
2026-12-03 15:11:36 UTC  CROP  P21 P21_c02.jpg scan_box=247,1682,681,2158 size=638x700 on=G06
2026-12-03 15:12:25 UTC  CROP  P13 P13_c02.jpg scan_box=815,1453,1056,1573 size=700x349
2026-12-03 15:14:09 UTC  READINGS  places=18 letters=33 seen_sha256=2c29c980a43fe9767ef8f70b88ed85668ac7e1ece3a26e86a6869036820db59b
2026-12-03 15:15:20 UTC  CROP  P15 P15_c01.jpg scan_box=310,1802,734,1920 size=700x195
2026-12-03 15:19:05 UTC  APPLY  places=18 changed=14 page_sha256=28f7647f21b2d9441c0c60c33be37f16ef4e4fb6489f2c99846e72dbc3825f2a answers_sha256=cf409aa55cc69bd920b8fb053610e33f5e7fb3c1fbb9794b4230d3a32b7f6aa5 unknown_commands=0
2026-12-03 15:19:05 UTC  DONE  all conditions hold
```
