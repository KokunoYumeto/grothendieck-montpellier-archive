# How the run worked: Q9_21_9_020

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q9_21_9_020

Page: cote 9, scan 20. Written by tools/done.py from out/progress.log, 2026-12-03 08:52:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 10 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 8 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:38:28 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=18
2026-12-03 08:39:59 UTC  CROP  P01 P01_c01.jpg scan_box=594,186,981,299 size=700x204
2026-12-03 08:39:59 UTC  CROP  P01 P01_c02.jpg scan_box=603,297,984,398 size=700x186
2026-12-03 08:39:59 UTC  CROP  P02 P02_c01.jpg scan_box=232,628,388,722 size=700x422
2026-12-03 08:40:00 UTC  CROP  P03 P03_c01.jpg scan_box=607,609,865,678 size=700x187 on=G02
2026-12-03 08:40:00 UTC  CROP  P05 P05_c01.jpg scan_box=662,675,1290,797 size=700x136
2026-12-03 08:40:00 UTC  CROP  P05 P05_c02.jpg scan_box=1194,672,1310,741 size=700x416
2026-12-03 08:40:00 UTC  CROP  P07 P07_c01.jpg scan_box=734,1196,1318,1407 size=700x253
2026-12-03 08:40:00 UTC  CROP  P08 P08_c01.jpg scan_box=548,1544,688,1645 size=700x505
2026-12-03 08:40:00 UTC  CROP  P08 P08_c02.jpg scan_box=902,1531,1040,1645 size=700x578
2026-12-03 08:40:01 UTC  CROP  P08 P08_c03.jpg scan_box=1100,1453,1450,1640 size=700x374
2026-12-03 08:40:01 UTC  CROP  P08 P08_c04.jpg scan_box=1425,1520,1605,1650 size=700x506
2026-12-03 08:40:01 UTC  CROP  P10 P10_c01.jpg scan_box=529,1827,994,1927 size=700x151
2026-12-03 08:40:01 UTC  CROP  P11 P11_c01.jpg scan_box=1149,1822,1511,1928 size=700x205
2026-12-03 08:40:01 UTC  CROP  P12 P12_c01.jpg scan_box=1060,1925,1282,2000 size=700x236
2026-12-03 08:40:01 UTC  CROP  P13 P13_c01.jpg scan_box=1465,1887,1740,1974 size=700x221
2026-12-03 08:40:01 UTC  CROP  P13 P13_c02.jpg scan_box=245,2079,372,2154 size=700x413
2026-12-03 08:40:02 UTC  CROP  P15 P15_c01.jpg scan_box=798,2029,1119,2117 size=700x192
2026-12-03 08:40:02 UTC  CROP  P15 P15_c02.jpg scan_box=816,2103,1180,2191 size=700x169
2026-12-03 08:40:02 UTC  CROP  P16 P16_c01.jpg scan_box=258,2180,636,2258 size=700x144
2026-12-03 08:40:02 UTC  CROP  P17 P17_c01.jpg scan_box=1012,2177,1396,2259 size=700x149
2026-12-03 08:40:02 UTC  CROP  P18 P18_c01.jpg scan_box=1397,2184,1556,2250 size=700x291
2026-12-03 08:41:28 UTC  READINGS  places=14 letters=27 seen_sha256=b254f7cb93551b8000bee93a2c89d06ae829538994e342bf80cd7140b709508a
2026-12-03 08:43:47 UTC  APPLY  places=14 changed=11 page_sha256=85dc2467bbf495ef40f9ac5ccb9fe25c6fc2becfaed0e1dc800df5048b9b3d99 answers_sha256=9740af39b6129a3e6004d2eb0d2985f323fe820864844d78fc0e22cb6b1d0bee unknown_commands=0
2026-12-03 08:43:47 UTC  DONE  all conditions hold
2026-12-03 08:52:02 UTC  DONE  all conditions hold
```
