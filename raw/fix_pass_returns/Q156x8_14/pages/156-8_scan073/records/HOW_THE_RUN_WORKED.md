# How the run worked: Q156x8_14_156-8_073

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_14_156-8_073

Page: cote 156-8, scan 73. Written by tools/done.py from out/progress.log, 2026-12-03 12:12:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 8 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 4 |
| SKELETON | 11 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 21 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 12 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:06:54 UTC  PLACES  places=23 pictures=4 his=0 placed_by_map=27
2026-12-03 12:07:54 UTC  CROP  P02 P02_c01.jpg scan_box=242,175,702,247 size=700x110
2026-12-03 12:07:54 UTC  CROP  P02 P02_c02.jpg scan_box=708,172,853,249 size=700x372
2026-12-03 12:07:54 UTC  CROP  P03 P03_c01.jpg scan_box=1257,129,1455,228 size=700x350
2026-12-03 12:07:54 UTC  CROP  P04 P04_c01.jpg scan_box=245,261,532,334 size=700x178
2026-12-03 12:07:54 UTC  CROP  P05 P05_c01.jpg scan_box=910,239,1382,318 size=700x117
2026-12-03 12:07:54 UTC  CROP  P06 P06_c01.jpg scan_box=949,320,1205,421 size=700x276
2026-12-03 12:07:54 UTC  CROP  P07 P07_c01.jpg scan_box=1016,423,1152,492 size=700x355
2026-12-03 12:07:55 UTC  CROP  P08 P08_c01.jpg scan_box=727,494,1011,585 size=700x224
2026-12-03 12:07:55 UTC  CROP  P09 P09_c01.jpg scan_box=537,724,726,830 size=700x393
2026-12-03 12:07:55 UTC  CROP  P10 P10_c01.jpg scan_box=1237,719,1380,799 size=700x392
2026-12-03 12:07:55 UTC  CROP  P11 P11_c01.jpg scan_box=295,838,466,900 size=700x254
2026-12-03 12:07:55 UTC  CROP  P13 P13_c01.jpg scan_box=1207,917,1587,1017 size=700x184
2026-12-03 12:07:55 UTC  CROP  P15 P15_c01.jpg scan_box=811,1015,898,1089 size=700x595
2026-12-03 12:07:55 UTC  CROP  P17 P17_c01.jpg scan_box=708,1079,783,1162 size=633x700
2026-12-03 12:07:56 UTC  CROP  P18 P18_c01.jpg scan_box=464,1206,581,1307 size=700x604
2026-12-03 12:07:56 UTC  CROP  P20 P20_c01.jpg scan_box=1070,1179,1144,1256 size=673x700
2026-12-03 12:07:56 UTC  CROP  P21 P21_c01.jpg scan_box=1237,1180,1352,1265 size=700x517
2026-12-03 12:07:56 UTC  CROP  P22 P22_c01.jpg scan_box=385,1272,446,1338 size=647x700
2026-12-03 12:07:56 UTC  CROP  P23 P23_c01.jpg scan_box=584,1264,650,1332 size=679x700
2026-12-03 12:07:56 UTC  CROP  P24 P24_c01.jpg scan_box=1219,1339,1376,1420 size=700x361
2026-12-03 12:07:56 UTC  CROP  P25 P25_c01.jpg scan_box=645,1417,803,1508 size=700x403
2026-12-03 12:07:57 UTC  CROP  P25 P25_c02.jpg scan_box=850,1430,990,1527 size=700x485
2026-12-03 12:07:57 UTC  CROP  P26 P26_c01.jpg scan_box=305,1535,627,1623 size=700x191
2026-12-03 12:07:57 UTC  CROP  P27 P27_c01.jpg scan_box=594,1772,738,1861 size=700x433
2026-12-03 12:07:57 UTC  CROP  P27 P27_c02.jpg scan_box=1229,1735,1318,1813 size=700x613
2026-12-03 12:09:46 UTC  CROP  P02 P02_c03.jpg scan_box=393,188,519,243 size=700x306
2026-12-03 12:09:47 UTC  READINGS  places=23 letters=44 seen_sha256=0422122219c0331ba3666c00582c4731303786abf4c75b1a4a45767e44f5b0bf
2026-12-03 12:12:46 UTC  APPLY  places=23 changed=10 page_sha256=df102a6e344954ffc113fa04e0b851bcbba18a372d06337ecc985b2a40fa0260 answers_sha256=eaaf32244389d9fb4d220bc580fb012c16e6cd5e74657a71f23de4721ca0078f unknown_commands=0
2026-12-03 12:12:46 UTC  DONE  all conditions hold
```
