# How the run worked: Q56_04_56_033

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q56_04_56_033

Page: cote 56, scan 33. Written by tools/done.py from out/progress.log, 2026-12-02 19:39:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 9 |
| PAGE | 3 |
| SKELETON | 2 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 19 |
| low | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 15 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:28:25 UTC  PLACES  places=22 pictures=7 his=0 placed_by_map=34
2026-12-02 19:29:16 UTC  CROP  P01 P01_c01.jpg scan_box=1581,40,1651,112 size=681x700
2026-12-02 19:29:16 UTC  CROP  P02 P02_c01.jpg scan_box=890,232,979,279 size=700x370
2026-12-02 19:29:17 UTC  CROP  P03 P03_c01.jpg scan_box=983,225,1036,275 size=700x660
2026-12-02 19:29:17 UTC  CROP  P04 P04_c01.jpg scan_box=1157,224,1214,277 size=700x651
2026-12-02 19:29:17 UTC  CROP  P05 P05_c01.jpg scan_box=712,301,828,353 size=700x314
2026-12-02 19:29:18 UTC  CROP  P07 P07_c01.jpg scan_box=426,384,896,444 size=700x89
2026-12-02 19:29:18 UTC  CROP  P08 P08_c01.jpg scan_box=1295,394,1359,455 size=700x667
2026-12-02 19:29:19 UTC  CROP  P09 P09_c01.jpg scan_box=1062,462,1117,506 size=700x560
2026-12-02 19:29:19 UTC  CROP  P13 P13_c01.jpg scan_box=665,670,732,722 size=700x543
2026-12-02 19:29:20 UTC  CROP  P14 P14_c01.jpg scan_box=337,739,707,796 size=700x108
2026-12-02 19:29:20 UTC  CROP  P15 P15_c01.jpg scan_box=512,809,811,887 size=700x183
2026-12-02 19:29:21 UTC  CROP  P16 P16_c01.jpg scan_box=1630,813,1681,873 size=595x700
2026-12-02 19:29:21 UTC  CROP  P17 P17_c01.jpg scan_box=823,957,890,1019 size=700x648
2026-12-02 19:29:22 UTC  CROP  P20 P20_c01.jpg scan_box=1002,1161,1275,1224 size=700x162
2026-12-02 19:29:22 UTC  CROP  P23 P23_c01.jpg scan_box=839,1231,910,1284 size=700x523
2026-12-02 19:29:22 UTC  CROP  P24 P24_c01.jpg scan_box=1313,1243,1392,1287 size=700x390
2026-12-02 19:29:23 UTC  CROP  P27 P27_c01.jpg scan_box=473,1343,872,1449 size=700x186
2026-12-02 19:29:23 UTC  CROP  P28 P28_c01.jpg scan_box=864,1388,943,1447 size=700x523
2026-12-02 19:29:24 UTC  CROP  P31 P31_c01.jpg scan_box=842,1666,1059,1704 size=700x123
2026-12-02 19:29:25 UTC  CROP  P35 P35_c01.jpg scan_box=38,1501,149,1593 size=700x580 on=page.jpg
2026-12-02 19:30:02 UTC  READINGS  places=22 letters=43 seen_sha256=17502e7cf570d6e4fd30d3af3e2b5b96a498451c953b9aa00f1c444ae5345e05
2026-12-02 19:30:53 UTC  CROP  X01 X01_c01.jpg scan_box=802,605,880,646 size=700x368 on=G03
2026-12-02 19:32:45 UTC  APPLY  places=22 changed=5 page_sha256=8aa4361572b41af08e465c42ce3f0cb21501019f2a89ee911717eb76f4dc2fcb answers_sha256=9c175c36ed901e28bb149649a5f2a28f7ff3c132dfe5906ba865eb615973f054 unknown_commands=0
2026-12-02 19:32:45 UTC  DONE  all conditions hold
2026-12-02 19:39:47 UTC  DONE  all conditions hold
```
