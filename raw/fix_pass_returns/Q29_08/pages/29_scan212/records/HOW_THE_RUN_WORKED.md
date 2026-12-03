# How the run worked: Q29_08_29_212

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_08_29_212

Page: cote 29, scan 212. Written by tools/done.py from out/progress.log, 2026-12-03 14:19:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 2 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 3 |
| SKELETON | 3 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 14 |
| low | 3 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:13:04 UTC  PLACES  places=18 pictures=4 his=2 placed_by_map=22
2026-12-03 14:13:46 UTC  CROP  P01 P01_c01.jpg scan_box=290,42,422,122 size=700x424
2026-12-03 14:13:46 UTC  CROP  P02 P02_c01.jpg scan_box=764,60,1057,113 size=700x127
2026-12-03 14:13:47 UTC  CROP  P03 P03_c01.jpg scan_box=297,193,561,262 size=700x183
2026-12-03 14:13:47 UTC  CROP  P05 P05_c01.jpg scan_box=887,214,1001,272 size=700x356
2026-12-03 14:13:47 UTC  CROP  P07 P07_c01.jpg scan_box=297,279,683,355 size=700x138
2026-12-03 14:13:47 UTC  CROP  P08 P08_c01.jpg scan_box=715,280,954,350 size=700x205
2026-12-03 14:13:47 UTC  CROP  P09 P09_c01.jpg scan_box=1051,293,1160,353 size=700x385
2026-12-03 14:13:47 UTC  CROP  P10 P10_c01.jpg scan_box=304,431,880,563 size=700x160
2026-12-03 14:13:48 UTC  CROP  P10 P10_c02.jpg scan_box=886,919,1230,1048 size=700x262
2026-12-03 14:13:48 UTC  CROP  P11 P11_c01.jpg scan_box=711,1206,824,1270 size=700x396
2026-12-03 14:13:48 UTC  CROP  P14 P14_c01.jpg scan_box=876,1329,1463,1429 size=700x119
2026-12-03 14:13:48 UTC  CROP  P15 P15_c01.jpg scan_box=853,1429,1167,1501 size=700x161
2026-12-03 14:13:48 UTC  CROP  P16 P16_c01.jpg scan_box=1154,1570,1668,1643 size=700x99
2026-12-03 14:13:48 UTC  CROP  P17 P17_c01.jpg scan_box=468,1835,569,1897 size=700x430
2026-12-03 14:13:49 UTC  CROP  P18 P18_c01.jpg scan_box=610,1822,744,1890 size=700x355
2026-12-03 14:13:49 UTC  CROP  P19 P19_c01.jpg scan_box=887,1796,1187,1867 size=700x166
2026-12-03 14:13:49 UTC  CROP  P21 P21_c01.jpg scan_box=382,1876,861,1983 size=700x156
2026-12-03 14:13:49 UTC  CROP  P22 P22_c01.jpg scan_box=1453,1836,1652,1907 size=700x250
2026-12-03 14:14:25 UTC  CROP  P16 P16_c02.jpg scan_box=369,1611,632,1719 size=700x287
2026-12-03 14:14:25 UTC  CROP  P23 P23_c01.jpg scan_box=306,434,523,601 size=700x539 on=G02
2026-12-03 14:14:59 UTC  CROP  P10 P10_c03.jpg scan_box=621,568,979,679 size=700x217
2026-12-03 14:15:24 UTC  READINGS  places=18 letters=36 seen_sha256=14bb38957de314e4f73d4e1330bd3abce0217a23b0c4efc353440a277af3c27f
2026-12-03 14:19:33 UTC  APPLY  places=18 changed=8 page_sha256=993625ebb1c2fb3ee7fa71a98ad6a35e629b8a2787a3367184289bebf5f41daa answers_sha256=20496200bb71fd83ce0551d7982e6011b2d3e512dcbf53749ee5188a9e518f13 unknown_commands=0
2026-12-03 14:19:33 UTC  DONE  all conditions hold
```
