# How the run worked: Q157x5_12_157-5_064

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_12_157-5_064

Page: cote 157-5, scan 64. Written by tools/done.py from out/progress.log, 2026-12-03 16:32:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |
| low | 6 |
| medium | 5 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:06:50 UTC  PLACES  places=16 pictures=6 his=0 placed_by_map=29
2026-12-03 16:09:18 UTC  CROP  P01 P01_c01.jpg scan_box=710,142,782,208 size=700x642
2026-12-03 16:09:19 UTC  CROP  P02 P02_c01.jpg scan_box=269,232,565,319 size=700x206
2026-12-03 16:09:19 UTC  CROP  P03 P03_c01.jpg scan_box=916,198,1177,301 size=700x276
2026-12-03 16:09:19 UTC  CROP  P07 P07_c01.jpg scan_box=934,367,1405,481 size=700x169
2026-12-03 16:09:19 UTC  CROP  P08 P08_c01.jpg scan_box=223,1027,741,1150 size=700x166
2026-12-03 16:09:19 UTC  CROP  P09 P09_c01.jpg scan_box=1385,984,1527,1094 size=700x542
2026-12-03 16:09:20 UTC  CROP  P10 P10_c01.jpg scan_box=1133,1104,1229,1202 size=686x700
2026-12-03 16:09:20 UTC  CROP  P13 P13_c01.jpg scan_box=1065,1154,1493,1269 size=700x188
2026-12-03 16:09:20 UTC  CROP  P14 P14_c01.jpg scan_box=1066,1243,1352,1349 size=700x259
2026-12-03 16:09:20 UTC  CROP  P19 P19_c01.jpg scan_box=976,1601,1491,1709 size=700x147
2026-12-03 16:09:21 UTC  CROP  P26 P26_c01.jpg scan_box=626,2091,745,2205 size=700x671
2026-12-03 16:09:21 UTC  CROP  P27 P27_c01.jpg scan_box=401,2212,519,2305 size=700x552
2026-12-03 16:09:21 UTC  CROP  P28 P28_c01.jpg scan_box=631,2202,730,2288 size=700x608
2026-12-03 16:09:21 UTC  CROP  P29 P29_c01.jpg scan_box=1365,2149,1593,2259 size=700x338
2026-12-03 16:09:21 UTC  CROP  P30 P30_c01.jpg scan_box=39,982,643,1498 size=700x598 on=page.jpg
2026-12-03 16:09:22 UTC  CROP  P31 P31_c01.jpg scan_box=23,1562,257,1909 size=472x700
2026-12-03 16:11:47 UTC  CROP  X01 X01_c01.jpg scan_box=669,1028,827,1107 size=700x350 on=G03
2026-12-03 16:11:47 UTC  CROP  P23 P23_c01.jpg scan_box=950,1717,1120,1801 size=700x346
2026-12-03 16:15:15 UTC  READINGS  places=16 letters=16 seen_sha256=605996fc8d900d458aa473f1a1ab0cde29a9b1a38a34e48294d29f425bfceb6c
2026-12-03 16:24:16 UTC  APPLY  places=16 changed=13 page_sha256=c0ee70dee3bcae380f180ce189a5590efa1dd89312aa2fa7e00c6b3ba04973c5 answers_sha256=2ca98512c540807766712c10bf37bf04a81e7f09bf0b2e09e49378ec8a9b9321 unknown_commands=0
2026-12-03 16:24:16 UTC  DONE  all conditions hold
2026-12-03 16:32:27 UTC  DONE  all conditions hold
```
