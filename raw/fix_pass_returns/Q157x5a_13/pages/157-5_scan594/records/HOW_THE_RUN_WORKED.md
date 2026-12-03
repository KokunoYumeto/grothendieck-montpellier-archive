# How the run worked: Q157x5a_13_157-5_594

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_13_157-5_594

Page: cote 157-5, scan 594. Written by tools/done.py from out/progress.log, 2026-12-03 16:37:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:29:47 UTC  PLACES  places=6 pictures=3 his=0 placed_by_map=23
2026-12-03 16:30:44 UTC  CROP  P01 P01_c01.jpg scan_box=95,183,172,244 size=700x555 on=page.jpg
2026-12-03 16:30:44 UTC  CROP  P02 P02_c01.jpg scan_box=474,111,612,230 size=700x604
2026-12-03 16:30:44 UTC  CROP  P02 P02_c02.jpg scan_box=698,112,810,212 size=700x625
2026-12-03 16:30:44 UTC  CROP  P09 P09_c01.jpg scan_box=219,814,401,943 size=700x496
2026-12-03 16:30:44 UTC  CROP  P19 P19_c01.jpg scan_box=1271,1724,1366,1882 size=421x700
2026-12-03 16:30:45 UTC  CROP  P20 P20_c01.jpg scan_box=1356,1728,1526,1839 size=700x457
2026-12-03 16:30:45 UTC  CROP  P21 P21_c01.jpg scan_box=254,1955,595,2059 size=700x213
2026-12-03 16:31:49 UTC  CROP  P21 P21_c02.jpg scan_box=391,1949,502,2031 size=700x517
2026-12-03 16:32:17 UTC  READINGS  places=6 letters=6 seen_sha256=be215d2c3e226dcfa3f844962c3c5c0759d7432eed7446552a1774f06672d971
2026-12-03 16:34:05 UTC  CROP  X01 X01_c01.jpg scan_box=897,1114,1162,1246 size=700x349 on=G02
2026-12-03 16:34:05 UTC  CROP  X02 X02_c01.jpg scan_box=1223,1112,1513,1209 size=700x234 on=G02
2026-12-03 16:34:05 UTC  CROP  X03 X03_c01.jpg scan_box=1203,2135,1584,2277 size=700x261 on=G03
2026-12-03 16:34:05 UTC  CROP  X04 X04_c01.jpg scan_box=877,363,1039,488 size=700x540 on=G01
2026-12-03 16:37:35 UTC  APPLY  places=6 changed=6 page_sha256=525aad72fa57f0053535e4e62c6b5a571e5ab2c17131a91e0670f6f19152b2c9 answers_sha256=86d864cfc00aa6eedd4b36392055fa274f3cce30f0badd6e36adc1f064357fbe unknown_commands=0
2026-12-03 16:37:35 UTC  DONE  all conditions hold
2026-12-03 16:37:56 UTC  DONE  all conditions hold
```
