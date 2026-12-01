# How the run worked: FIXA32_79_024

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA32_79_024

Page: cote 79, scan 24. Written by tools/done.py from out/progress.log, 2026-12-01 15:33:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 3 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 11:06:20 UTC  PLACES  places=10 pictures=6 his=0 placed_by_map=0
2026-12-01 11:06:50 UTC  CROP  P01 P01_c01.jpg scan_box=572,53,932,146 size=700x181
2026-12-01 11:06:50 UTC  CROP  P02 P02_c01.jpg scan_box=288,128,964,269 size=700x146 on=G02
2026-12-01 11:06:50 UTC  CROP  P03 P03_c01.jpg scan_box=303,272,600,365 size=700x219
2026-12-01 11:06:50 UTC  CROP  P04 P04_c01.jpg scan_box=298,521,844,784 size=700x337 on=page.jpg
2026-12-01 11:06:50 UTC  CROP  P04 P04_c02.jpg scan_box=816,497,1657,784 size=700x239 on=page.jpg
2026-12-01 11:06:50 UTC  CROP  P05 P05_c01.jpg scan_box=505,910,837,1038 size=700x270 on=page.jpg
2026-12-01 11:06:51 UTC  CROP  P05 P05_c02.jpg scan_box=804,895,1215,1034 size=700x237 on=page.jpg
2026-12-01 11:06:51 UTC  CROP  P05 P05_c03.jpg scan_box=497,994,844,1138 size=700x290 on=page.jpg
2026-12-01 11:06:51 UTC  CROP  P05 P05_c04.jpg scan_box=832,982,1227,1134 size=700x269 on=page.jpg
2026-12-01 11:06:51 UTC  CROP  P06 P06_c01.jpg scan_box=484,1218,628,1310 size=700x447
2026-12-01 11:06:51 UTC  CROP  P07 P07_c01.jpg scan_box=1005,1172,1606,1269 size=700x113
2026-12-01 11:06:51 UTC  CROP  P08 P08_c01.jpg scan_box=860,1321,1101,1424 size=700x299
2026-12-01 11:06:51 UTC  CROP  P09 P09_c01.jpg scan_box=660,1826,791,1924 size=700x524
2026-12-01 11:06:51 UTC  CROP  P10 P10_c01.jpg scan_box=996,1924,1420,2038 size=700x188
2026-12-01 11:06:51 UTC  CROP  P10 P10_c02.jpg scan_box=852,2044,1637,2192 size=700x132 on=page.jpg
2026-12-01 11:07:34 UTC  READINGS  places=10 letters=16 seen_sha256=7b582f6ea07ef213718bc57857dd19b4c05c16c27ea1fcc9df4ff65529fe0ebb
2026-12-01 11:07:58 UTC  CROP  P02 P02_c02.jpg scan_box=390,186,598,261 size=700x252 on=G02
2026-12-01 11:07:58 UTC  CROP  P04 P04_c03.jpg scan_box=1342,652,1554,792 size=700x462 on=page.jpg
2026-12-01 11:07:58 UTC  CROP  P05 P05_c05.jpg scan_box=669,1010,813,1118 size=700x525 on=page.jpg
2026-12-01 11:07:58 UTC  CROP  P07 P07_c02.jpg scan_box=1411,1162,1597,1267 size=700x395
2026-12-01 11:07:58 UTC  CROP  P10 P10_c03.jpg scan_box=1465,2056,1661,2156 size=700x357 on=page.jpg
2026-12-01 11:08:50 UTC  APPLY  places=10 changed=5 page_sha256=e67430f0591c227f410ee5a5a3659427c66bcd00bf63c11eb66f1fa8664beec0 answers_sha256=66dc6b4b179f1e8396ea8d072c5735e25ce2b0c5e754a686f99cc51018b6cbd7 unknown_commands=0
2026-12-01 11:09:28 UTC  DONE  all conditions hold
2026-12-01 15:33:15 UTC  DONE  all conditions hold
```
