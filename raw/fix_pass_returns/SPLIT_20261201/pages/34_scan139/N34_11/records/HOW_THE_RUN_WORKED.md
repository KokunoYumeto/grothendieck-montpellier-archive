# How the run worked: N34_11_34_139

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_11_34_139

Page: cote 34, scan 139. Written by tools/done.py from out/progress.log, 2026-12-01 18:14:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 4 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 18:01:23 UTC  PLACES  places=12 pictures=3 his=0 placed_by_map=13
2026-12-01 18:02:08 UTC  CROP  P01 P01_c01.jpg scan_box=816,61,1334,142 size=700x109
2026-12-01 18:02:09 UTC  CROP  P03 P03_c01.jpg scan_box=745,127,1138,181 size=700x96
2026-12-01 18:02:09 UTC  CROP  P03 P03_c02.jpg scan_box=1133,125,1556,171 size=700x76
2026-12-01 18:02:09 UTC  CROP  P07 P07_c01.jpg scan_box=998,703,1344,797 size=700x190
2026-12-01 18:02:10 UTC  CROP  P09 P09_c01.jpg scan_box=426,802,591,878 size=700x322
2026-12-01 18:02:10 UTC  CROP  P12 P12_c01.jpg scan_box=632,889,1005,963 size=700x139
2026-12-01 18:02:10 UTC  CROP  P13 P13_c01.jpg scan_box=1029,889,1267,963 size=700x218
2026-12-01 18:02:11 UTC  CROP  P14 P14_c01.jpg scan_box=271,971,503,1047 size=700x229
2026-12-01 18:02:11 UTC  CROP  P15 P15_c01.jpg scan_box=546,975,1102,1075 size=700x126
2026-12-01 18:02:11 UTC  CROP  P15 P15_c02.jpg scan_box=1187,965,1560,1078 size=700x212
2026-12-01 18:02:12 UTC  CROP  P20 P20_c01.jpg scan_box=867,1489,1051,1549 size=700x228
2026-12-01 18:02:12 UTC  CROP  P21 P21_c01.jpg scan_box=1031,1508,1373,1593 size=700x174
2026-12-01 18:02:12 UTC  CROP  P22 P22_c01.jpg scan_box=1490,1515,1626,1582 size=700x345
2026-12-01 18:02:13 UTC  CROP  P23 P23_c01.jpg scan_box=492,1621,823,1691 size=700x148
2026-12-01 18:03:26 UTC  READINGS  places=12 letters=23 seen_sha256=c6cd25ab424c592eaae344caca33e510442b5b86667032f5604e5860061d5c55
2026-12-01 18:04:25 UTC  CROP  P21 P21_c02.jpg scan_box=1271,1522,1363,1582 size=700x457
2026-12-01 18:04:25 UTC  CROP  P23 P23_c02.jpg scan_box=588,1626,738,1688 size=700x289
2026-12-01 18:05:42 UTC  APPLY  places=12 changed=8 page_sha256=580be7c2a3b48a2d9a486ad47af3a8cbbcd6a6b36c7d6bbfe53fc072a64e6448 answers_sha256=a811f2665d18f557e014c992a5116c6c54b61073f58c46e034a3f14df5761be1 unknown_commands=0
2026-12-01 18:05:43 UTC  DONE  all conditions hold
2026-12-01 18:13:35 UTC  APPLY  places=12 changed=8 page_sha256=580be7c2a3b48a2d9a486ad47af3a8cbbcd6a6b36c7d6bbfe53fc072a64e6448 answers_sha256=11b2ca9fd9f6fc9954b2727286400e2edea73b5aae051f10190b39018e9df5f0 unknown_commands=0
2026-12-01 18:13:35 UTC  DONE  all conditions hold
2026-12-01 18:14:28 UTC  DONE  all conditions hold
```
