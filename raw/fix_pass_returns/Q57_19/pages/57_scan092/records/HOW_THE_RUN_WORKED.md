# How the run worked: Q57_19_57_092

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_19_57_092

Page: cote 57, scan 92. Written by tools/done.py from out/progress.log, 2026-12-03 11:55:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 3 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PLAIN | 1 |
| SKELETON | 12 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 17 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 19 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:49:31 UTC  PLACES  places=24 pictures=5 his=0 placed_by_map=31
2026-12-03 11:50:29 UTC  CROP  P02 P02_c01.jpg scan_box=988,87,1069,155 size=700x588
2026-12-03 11:50:29 UTC  CROP  P03 P03_c01.jpg scan_box=347,180,475,250 size=700x383
2026-12-03 11:50:30 UTC  CROP  P05 P05_c01.jpg scan_box=672,394,758,487 size=647x700
2026-12-03 11:50:30 UTC  CROP  P06 P06_c01.jpg scan_box=1003,398,1230,475 size=700x237
2026-12-03 11:50:30 UTC  CROP  P07 P07_c01.jpg scan_box=536,439,749,561 size=700x401
2026-12-03 11:50:30 UTC  CROP  P08 P08_c01.jpg scan_box=1274,494,1510,568 size=700x219
2026-12-03 11:50:30 UTC  CROP  P11 P11_c01.jpg scan_box=767,582,828,667 size=502x700
2026-12-03 11:50:30 UTC  CROP  P12 P12_c01.jpg scan_box=1002,586,1061,654 size=607x700
2026-12-03 11:50:31 UTC  CROP  P13 P13_c01.jpg scan_box=263,692,481,756 size=700x206
2026-12-03 11:50:31 UTC  CROP  P14 P14_c01.jpg scan_box=522,699,665,767 size=700x333
2026-12-03 11:50:31 UTC  CROP  P15 P15_c01.jpg scan_box=1318,673,1604,758 size=700x208
2026-12-03 11:50:31 UTC  CROP  P16 P16_c01.jpg scan_box=595,778,854,849 size=700x192
2026-12-03 11:50:31 UTC  CROP  P18 P18_c01.jpg scan_box=1471,763,1605,831 size=700x355
2026-12-03 11:50:31 UTC  CROP  P18 P18_c02.jpg scan_box=246,907,408,970 size=700x272
2026-12-03 11:50:31 UTC  CROP  P20 P20_c01.jpg scan_box=1176,882,1306,948 size=700x355
2026-12-03 11:50:32 UTC  CROP  P21 P21_c01.jpg scan_box=1452,974,1552,1064 size=700x630
2026-12-03 11:50:32 UTC  CROP  P22 P22_c01.jpg scan_box=275,1272,347,1326 size=700x525
2026-12-03 11:50:32 UTC  CROP  P25 P25_c01.jpg scan_box=192,1349,694,1456 size=700x149
2026-12-03 11:50:32 UTC  CROP  P25 P25_c02.jpg scan_box=293,1422,679,1520 size=700x178
2026-12-03 11:50:32 UTC  CROP  P26 P26_c01.jpg scan_box=914,1270,1385,1357 size=700x129
2026-12-03 11:50:32 UTC  CROP  P27 P27_c01.jpg scan_box=681,1449,861,1524 size=700x292
2026-12-03 11:50:33 UTC  CROP  P30 P30_c01.jpg scan_box=850,1738,1275,1830 size=700x152
2026-12-03 11:50:33 UTC  CROP  P31 P31_c01.jpg scan_box=521,1923,1073,2012 size=700x113
2026-12-03 11:50:33 UTC  CROP  P31 P31_c02.jpg scan_box=1071,1914,1168,1986 size=700x520
2026-12-03 11:50:33 UTC  CROP  P32 P32_c01.jpg scan_box=1184,1912,1397,1980 size=700x223
2026-12-03 11:50:33 UTC  CROP  P33 P33_c01.jpg scan_box=19,1504,414,1714 size=700x372 on=page.jpg
2026-12-03 11:50:33 UTC  CROP  P34 P34_c01.jpg scan_box=277,1493,410,1672 size=520x700 on=page.jpg
2026-12-03 11:52:05 UTC  READINGS  places=24 letters=47 seen_sha256=afa416b9ee5c965a988c0ddf00aba15b137e2c834234a6f32618917146244f42
2026-12-03 11:53:37 UTC  CROP  P25 P25_c03.jpg scan_box=528,1357,646,1442 size=700x504
2026-12-03 11:55:26 UTC  APPLY  places=24 changed=5 page_sha256=09642bdc506ae0272680595351cb8365fc1199a3f61c903fa0a29a105cbeefdc answers_sha256=2a1d0af4bce2617874e4fa20d0b3554c354d4eec262f4101232d2b95eea39ab1 unknown_commands=0
2026-12-03 11:55:26 UTC  DONE  all conditions hold
```
