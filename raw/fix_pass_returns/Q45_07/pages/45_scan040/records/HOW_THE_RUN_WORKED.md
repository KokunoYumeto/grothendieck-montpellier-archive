# How the run worked: Q45_07_45_040

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q45_07_45_040

Page: cote 45, scan 40. Written by tools/done.py from out/progress.log, 2026-12-03 20:52:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 4 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 13 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 13 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:37:22 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=21
2026-12-03 20:37:44 UTC  CROP  P01 P01_c01.jpg scan_box=328,58,438,145 size=700x554
2026-12-03 20:37:44 UTC  CROP  P02 P02_c01.jpg scan_box=1030,60,1323,169 size=700x260
2026-12-03 20:37:44 UTC  CROP  P03 P03_c01.jpg scan_box=613,151,779,244 size=700x392
2026-12-03 20:37:44 UTC  CROP  P04 P04_c01.jpg scan_box=549,268,1080,361 size=700x123
2026-12-03 20:37:45 UTC  CROP  P05 P05_c01.jpg scan_box=1317,262,1589,357 size=700x244
2026-12-03 20:37:45 UTC  CROP  P07 P07_c01.jpg scan_box=585,508,894,610 size=700x231
2026-12-03 20:37:45 UTC  CROP  P08 P08_c01.jpg scan_box=1430,435,1701,589 size=700x398
2026-12-03 20:37:45 UTC  CROP  P09 P09_c01.jpg scan_box=1562,512,1726,603 size=700x388
2026-12-03 20:37:45 UTC  CROP  P10 P10_c01.jpg scan_box=771,612,1106,712 size=700x209
2026-12-03 20:37:45 UTC  CROP  P12 P12_c01.jpg scan_box=258,829,359,921 size=700x638
2026-12-03 20:37:45 UTC  CROP  P14 P14_c01.jpg scan_box=543,988,888,1108 size=700x243
2026-12-03 20:37:45 UTC  CROP  P15 P15_c01.jpg scan_box=1288,997,1509,1101 size=700x329
2026-12-03 20:37:45 UTC  CROP  P16 P16_c01.jpg scan_box=953,1285,1114,1391 size=700x461
2026-12-03 20:37:45 UTC  CROP  P16 P16_c02.jpg scan_box=1219,1291,1436,1395 size=700x335
2026-12-03 20:37:46 UTC  CROP  P17 P17_c01.jpg scan_box=822,1463,1168,1567 size=700x210
2026-12-03 20:37:46 UTC  CROP  P19 P19_c01.jpg scan_box=996,1656,1255,1753 size=700x262
2026-12-03 20:37:46 UTC  CROP  P20 P20_c01.jpg scan_box=1362,1641,1712,1733 size=700x184
2026-12-03 20:37:59 UTC  CROP  P06 P06_c01.jpg scan_box=1199,493,1452,608 size=700x318 on=page.jpg
2026-12-03 20:38:00 UTC  CROP  P14 P14_c02.jpg scan_box=78,1081,868,1251 size=700x151 on=page.jpg
2026-12-03 20:38:00 UTC  CROP  P20 P20_c02.jpg scan_box=43,1660,619,1842 size=700x221 on=page.jpg
2026-12-03 20:38:16 UTC  READINGS  places=17 letters=33 seen_sha256=99231f84bf7a30d4e3531e94cb7f738b3b8447cf34b1e50640e58e88084abb9f
2026-12-03 20:39:03 UTC  APPLY  places=17 changed=4 page_sha256=3d4c394bf82c59c800475253ad4df68653f9a61593eb98d91101d7c2151bb5bf answers_sha256=422af8e693f538b19974639f23dfe10f5767131b1e7c54d29b72180e368461fb unknown_commands=0
2026-12-03 20:39:03 UTC  DONE  all conditions hold
2026-12-03 20:52:57 UTC  DONE  all conditions hold
```
