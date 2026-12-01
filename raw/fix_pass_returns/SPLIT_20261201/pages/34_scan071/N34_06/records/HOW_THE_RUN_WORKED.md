# How the run worked: N34_06_34_071

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_06_34_071

Page: cote 34, scan 71. Written by tools/done.py from out/progress.log, 2026-12-01 18:11:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 8 |

| decided by | places |
|---|---|
| PAGE | 2 |
| PLAIN | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 13 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 17:44:16 UTC  PLACES  places=15 pictures=8 his=0 placed_by_map=22
2026-12-01 17:45:15 UTC  CROP  P02 P02_c01.jpg scan_box=657,146,730,191 size=700x432
2026-12-01 17:45:16 UTC  CROP  P04 P04_c01.jpg scan_box=662,229,722,287 size=700x677
2026-12-01 17:45:17 UTC  CROP  P07 P07_c01.jpg scan_box=632,303,690,382 size=514x700
2026-12-01 17:45:17 UTC  CROP  P13 P13_c01.jpg scan_box=1486,558,1630,620 size=700x301
2026-12-01 17:45:18 UTC  CROP  P17 P17_c01.jpg scan_box=1529,853,1666,915 size=700x317
2026-12-01 17:45:18 UTC  CROP  P21 P21_c01.jpg scan_box=1209,962,1496,1065 size=700x251
2026-12-01 17:45:19 UTC  CROP  P22 P22_c01.jpg scan_box=1388,1008,1530,1078 size=700x345
2026-12-01 17:45:19 UTC  CROP  P25 P25_c01.jpg scan_box=841,1076,1059,1150 size=700x238
2026-12-01 17:45:20 UTC  CROP  P28 P28_c01.jpg scan_box=931,1216,1043,1313 size=700x606
2026-12-01 17:45:20 UTC  CROP  P32 P32_c01.jpg scan_box=486,1390,579,1481 size=700x685
2026-12-01 17:45:20 UTC  CROP  P33 P33_c01.jpg scan_box=650,1419,948,1490 size=700x167
2026-12-01 17:45:21 UTC  CROP  P39 P39_c01.jpg scan_box=1177,1555,1404,1638 size=700x256
2026-12-01 17:45:21 UTC  CROP  P43 P43_c01.jpg scan_box=1332,1691,1557,1764 size=700x227
2026-12-01 17:45:22 UTC  CROP  P45 P45_c01.jpg scan_box=1162,1911,1560,1996 size=700x149
2026-12-01 17:45:23 UTC  CROP  P11 P11_c01.jpg scan_box=590,574,768,649 size=700x295
2026-12-01 17:45:24 UTC  CROP  P06 P06_c01.jpg scan_box=265,309,490,383 size=700x230
2026-12-01 17:46:21 UTC  READINGS  places=15 letters=27 seen_sha256=2f7d457a561f6d5e264a4a290386c5e5301fa9ecccf61535e4de5f7c920c3b84
2026-12-01 17:47:07 UTC  CROP  P39 P39_c02.jpg scan_box=1180,1560,1246,1635 size=616x700
2026-12-01 17:48:30 UTC  APPLY  places=15 changed=8 page_sha256=8f9235301ffb7af513e765400a88d90701a56e567a7b1fb7e7980b4d0723635a answers_sha256=3ed5edf1cbff27464296a63298833740c15260b6f5ab1b1e6149ef45c96845fe unknown_commands=0
2026-12-01 17:48:30 UTC  DONE  all conditions hold
2026-12-01 18:10:44 UTC  APPLY  places=15 changed=8 page_sha256=8f9235301ffb7af513e765400a88d90701a56e567a7b1fb7e7980b4d0723635a answers_sha256=e7f3402919447c288e54539f329742494143704203e9a044743e4202ea86bada unknown_commands=0
2026-12-01 18:10:44 UTC  DONE  all conditions hold
2026-12-01 18:11:17 UTC  DONE  all conditions hold
```
