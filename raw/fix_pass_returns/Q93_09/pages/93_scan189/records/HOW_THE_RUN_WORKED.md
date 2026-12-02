# How the run worked: Q93_09_93_189

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_09_93_189

Page: cote 93, scan 189. Written by tools/done.py from out/progress.log, 2026-12-02 12:13:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 5 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:55:11 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=19
2026-12-02 11:56:24 UTC  CROP  P02 P02_c01.jpg scan_box=1448,200,1645,267 size=700x238
2026-12-02 11:56:24 UTC  CROP  P05 P05_c01.jpg scan_box=501,382,783,439 size=700x141
2026-12-02 11:56:25 UTC  CROP  P06 P06_c01.jpg scan_box=1358,336,1651,468 size=700x315
2026-12-02 11:56:25 UTC  CROP  P07 P07_c01.jpg scan_box=1028,414,1369,505 size=700x187
2026-12-02 11:56:26 UTC  CROP  P08 P08_c01.jpg scan_box=249,550,515,622 size=700x189
2026-12-02 11:56:27 UTC  CROP  P09 P09_c01.jpg scan_box=754,772,1451,863 size=700x91
2026-12-02 11:56:27 UTC  CROP  P10 P10_c01.jpg scan_box=574,871,739,941 size=700x297
2026-12-02 11:56:27 UTC  CROP  P11 P11_c01.jpg scan_box=260,1065,364,1136 size=700x478
2026-12-02 11:56:28 UTC  CROP  P13 P13_c01.jpg scan_box=270,1346,728,1414 size=700x104
2026-12-02 11:56:29 UTC  CROP  P14 P14_c01.jpg scan_box=343,1415,414,1485 size=700x690
2026-12-02 11:56:29 UTC  CROP  P15 P15_c01.jpg scan_box=1182,1574,1467,1668 size=700x231
2026-12-02 11:56:30 UTC  CROP  P15 P15_c02.jpg scan_box=1451,1563,1660,1664 size=700x338
2026-12-02 11:56:31 UTC  CROP  P16 P16_c01.jpg scan_box=861,1663,1156,1762 size=700x235
2026-12-02 11:56:31 UTC  CROP  P17 P17_c01.jpg scan_box=662,1757,822,1841 size=700x368
2026-12-02 11:56:32 UTC  CROP  P17 P17_c02.jpg scan_box=886,1756,1299,1841 size=700x144
2026-12-02 11:56:32 UTC  CROP  P18 P18_c01.jpg scan_box=1306,1743,1508,1814 size=700x246
2026-12-02 11:58:02 UTC  READINGS  places=14 letters=28 seen_sha256=bb2f5c94af5fa12290c4b936c11a8dd206560fead450df6f1b3ef4c90dfecfc9
2026-12-02 12:00:50 UTC  CROP  P19 P19_c01.jpg scan_box=269,1778,679,1934 size=700x266 on=G04
2026-12-02 12:01:31 UTC  APPLY  places=14 changed=7 page_sha256=f75703da20c7a2c4972a46e3db9cebabd9dc3783cf0cd1d579e3d62506e66dc5 answers_sha256=a8fd063c702da9ff24b40545a7fec341e724ef3499a8ea20f56ce72ed2e21ad8 unknown_commands=0
2026-12-02 12:01:32 UTC  DONE  all conditions hold
2026-12-02 12:13:03 UTC  DONE  all conditions hold
```
