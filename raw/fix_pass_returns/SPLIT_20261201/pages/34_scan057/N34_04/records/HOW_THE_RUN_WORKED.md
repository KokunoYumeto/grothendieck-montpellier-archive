# How the run worked: N34_04_34_057

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_04_34_057

Page: cote 34, scan 57. Written by tools/done.py from out/progress.log, 2026-12-01 18:05:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 2 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SENSE | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |

Flags (out/flags.tsv): 3.

## The log

```
2026-12-01 17:46:39 UTC  PLACES  places=9 pictures=5 his=0 placed_by_map=14
2026-12-01 17:47:34 UTC  CROP  P02 P02_c01.jpg scan_box=1068,47,1246,152 size=700x413
2026-12-01 17:47:34 UTC  CROP  P02 P02_c02.jpg scan_box=1242,63,1475,155 size=700x276
2026-12-01 17:47:35 UTC  CROP  P11 P11_c01.jpg scan_box=291,694,472,767 size=700x282
2026-12-01 17:47:35 UTC  CROP  P13 P13_c01.jpg scan_box=178,406,444,653 size=700x650 on=page.jpg
2026-12-01 17:47:35 UTC  CROP  P16 P16_c01.jpg scan_box=329,1010,519,1090 size=700x295
2026-12-01 17:47:35 UTC  CROP  P16 P16_c02.jpg scan_box=516,1003,755,1090 size=700x255
2026-12-01 17:47:36 UTC  CROP  P16 P16_c03.jpg scan_box=829,1010,1149,1103 size=700x203
2026-12-01 17:47:36 UTC  CROP  P20 P20_c01.jpg scan_box=902,1150,996,1231 size=700x603
2026-12-01 17:47:36 UTC  CROP  P20 P20_c02.jpg scan_box=1035,1149,1209,1233 size=700x338
2026-12-01 17:47:37 UTC  CROP  P21 P21_c01.jpg scan_box=316,1260,624,1351 size=700x207
2026-12-01 17:47:37 UTC  CROP  P23 P23_c01.jpg scan_box=525,1356,1075,1460 size=700x132
2026-12-01 17:47:37 UTC  CROP  P28 P28_c01.jpg scan_box=1099,1583,1303,1672 size=700x305
2026-12-01 17:47:37 UTC  CROP  P29 P29_c01.jpg scan_box=718,1726,1003,1814 size=700x216
2026-12-01 17:47:38 UTC  CROP  P29 P29_c02.jpg scan_box=1006,1722,1470,1821 size=700x149
2026-12-01 17:48:21 UTC  CROP  P16 P16_c04.jpg scan_box=1029,1015,1150,1077 size=700x359
2026-12-01 17:48:22 UTC  READINGS  places=9 letters=17 seen_sha256=81ed8943548f5118ef99b1fc84e79cdb77a50a6e5342f346c064e91aed0428d4
2026-12-01 17:49:45 UTC  APPLY  places=9 changed=5 page_sha256=a1eecf5b012da6e11a1021390aec8ff73520ee86792672b663699054332248a6 answers_sha256=f8a33888f39560da6808e5bc8bf59dc4c41d60c132951b782d99f3de72cd81f2 unknown_commands=0
2026-12-01 17:49:45 UTC  DONE  all conditions hold
2026-12-01 18:05:40 UTC  DONE  all conditions hold
```
