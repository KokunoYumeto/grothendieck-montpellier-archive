# How the run worked: Q156x9_13_156-9_062

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_13_156-9_062

Page: cote 156-9, scan 62. Written by tools/done.py from out/progress.log, 2026-12-03 14:44:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 6 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SKELETON | 7 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 12 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 2 |
| kept, without a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:38:50 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=21
2026-12-03 14:39:51 UTC  CROP  P02 P02_c01.jpg scan_box=1391,125,1539,216 size=700x430
2026-12-03 14:39:51 UTC  CROP  P03 P03_c01.jpg scan_box=756,234,1089,346 size=700x235
2026-12-03 14:39:51 UTC  CROP  P04 P04_c01.jpg scan_box=239,325,647,399 size=700x127
2026-12-03 14:39:51 UTC  CROP  P05 P05_c01.jpg scan_box=1129,492,1382,593 size=700x279
2026-12-03 14:39:51 UTC  CROP  P08 P08_c01.jpg scan_box=968,691,1602,797 size=700x117
2026-12-03 14:39:52 UTC  CROP  P10 P10_c01.jpg scan_box=620,897,1135,985 size=700x120
2026-12-03 14:39:52 UTC  CROP  P12 P12_c01.jpg scan_box=272,1169,455,1228 size=700x226
2026-12-03 14:39:52 UTC  CROP  P15 P15_c01.jpg scan_box=843,1305,1109,1392 size=700x229
2026-12-03 14:39:52 UTC  CROP  P16 P16_c01.jpg scan_box=544,1517,700,1637 size=700x538
2026-12-03 14:39:52 UTC  CROP  P17 P17_c01.jpg scan_box=921,1723,1158,1864 size=700x416
2026-12-03 14:39:52 UTC  CROP  P18 P18_c01.jpg scan_box=485,2001,623,2097 size=700x487
2026-12-03 14:39:53 UTC  CROP  P18 P18_c02.jpg scan_box=1261,1914,1568,2056 size=700x324
2026-12-03 14:39:53 UTC  CROP  P20 P20_c01.jpg scan_box=529,2150,832,2245 size=700x219
2026-12-03 14:39:53 UTC  CROP  P20 P20_c02.jpg scan_box=1193,2129,1657,2223 size=700x142
2026-12-03 14:39:53 UTC  CROP  P21 P21_c01.jpg scan_box=1390,2203,1635,2324 size=700x346
2026-12-03 14:41:23 UTC  READINGS  places=18 letters=35 seen_sha256=f1fa7ec8fa03a4f286f66baab5c1b79ad48a34d7e40ac565d93dbf4b56e672ff
2026-12-03 14:44:45 UTC  APPLY  places=18 changed=11 page_sha256=b2890c1d007d831edf28d1ffdfb09af65008dfbcd3541d5545665304e2206fab answers_sha256=4cb4434d884f4b27dd3c72f0e85a45d7f026dcef1c54a29edc66b6d6eaf8d41d unknown_commands=0
2026-12-03 14:44:45 UTC  DONE  all conditions hold
```
