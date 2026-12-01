# How the run worked: P78_10_78_048

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P78_10_78_048

Page: cote 78, scan 48. Written by tools/done.py from out/progress.log, 2026-12-01 18:41:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 2 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SKELETON | 5 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 18:37:44 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=14
2026-12-01 18:38:37 UTC  CROP  P01 P01_c01.jpg scan_box=504,126,640,227 size=700x520
2026-12-01 18:38:38 UTC  CROP  P05 P05_c01.jpg scan_box=268,856,519,970 size=700x318
2026-12-01 18:38:38 UTC  CROP  P05 P05_c02.jpg scan_box=948,820,1239,979 size=700x382
2026-12-01 18:38:38 UTC  CROP  P05 P05_c03.jpg scan_box=288,970,912,1081 size=700x125
2026-12-01 18:38:39 UTC  CROP  P05 P05_c04.jpg scan_box=1008,973,1307,1098 size=700x293
2026-12-01 18:38:39 UTC  CROP  P05 P05_c05.jpg scan_box=677,1083,946,1185 size=700x265
2026-12-01 18:38:39 UTC  CROP  P05 P05_c06.jpg scan_box=1004,1096,1305,1199 size=700x240
2026-12-01 18:38:40 UTC  CROP  P06 P06_c01.jpg scan_box=739,1232,958,1351 size=700x380
2026-12-01 18:38:40 UTC  CROP  P08 P08_c01.jpg scan_box=1004,1329,1371,1421 size=700x175
2026-12-01 18:38:41 UTC  CROP  P09 P09_c01.jpg scan_box=287,1428,598,1557 size=700x290
2026-12-01 18:38:41 UTC  CROP  P10 P10_c01.jpg scan_box=1000,1429,1071,1511 size=606x700
2026-12-01 18:38:42 UTC  CROP  P12 P12_c01.jpg scan_box=1051,1776,1144,1878 size=638x700
2026-12-01 18:38:42 UTC  CROP  P14 P14_c01.jpg scan_box=732,2205,1207,2324 size=700x175
2026-12-01 18:38:42 UTC  CROP  P03 P03_c01.jpg scan_box=271,311,893,646 size=700x377 on=page.jpg
2026-12-01 18:38:43 UTC  CROP  P03 P03_c02.jpg scan_box=876,311,1598,658 size=700x336 on=page.jpg
2026-12-01 18:39:41 UTC  READINGS  places=12 letters=24 seen_sha256=6d7f21c65090b02a4fbe4bc633530cbd57f4dcf10b1d68c5085ba35220414334
2026-12-01 18:41:26 UTC  APPLY  places=12 changed=2 page_sha256=25494cbf757bc56dc94e711f5b6e69acc6fa00a513a72bd3bc425b589674ef68 answers_sha256=016676f03b493421e93f4036c0906a2f2c8567b66b94ee7f1f62f128637f170d unknown_commands=0
2026-12-01 18:41:26 UTC  DONE  all conditions hold
```
