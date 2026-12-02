# How the run worked: Q84_01_84_057

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q84_01_84_057

Page: cote 84, scan 57. Written by tools/done.py from out/progress.log, 2026-12-02 12:04:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 1 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 16 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 12 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:24:41 UTC  PLACES  places=20 pictures=6 his=0 placed_by_map=30
2026-12-02 11:26:20 UTC  CROP  P01 P01_c01.jpg scan_box=199,49,438,144 size=700x278
2026-12-02 11:26:21 UTC  CROP  P02 P02_c01.jpg scan_box=633,126,922,213 size=700x211
2026-12-02 11:26:21 UTC  CROP  P02 P02_c02.jpg scan_box=1039,112,1275,210 size=700x291
2026-12-02 11:26:21 UTC  CROP  P04 P04_c01.jpg scan_box=1003,226,1322,292 size=700x145
2026-12-02 11:26:21 UTC  CROP  P06 P06_c01.jpg scan_box=237,363,320,403 size=700x337
2026-12-02 11:26:21 UTC  CROP  P07 P07_c01.jpg scan_box=643,337,991,396 size=700x119
2026-12-02 11:26:22 UTC  CROP  P08 P08_c01.jpg scan_box=263,388,821,460 size=700x90
2026-12-02 11:26:22 UTC  CROP  P11 P11_c01.jpg scan_box=574,679,719,733 size=700x261
2026-12-02 11:26:22 UTC  CROP  P12 P12_c01.jpg scan_box=1190,651,1484,724 size=700x174
2026-12-02 11:26:22 UTC  CROP  P15 P15_c01.jpg scan_box=530,852,811,921 size=700x172
2026-12-02 11:26:22 UTC  CROP  P16 P16_c01.jpg scan_box=1240,967,1564,1072 size=700x227
2026-12-02 11:26:22 UTC  CROP  P17 P17_c01.jpg scan_box=351,1185,706,1306 size=700x239
2026-12-02 11:26:23 UTC  CROP  P18 P18_c01.jpg scan_box=422,1293,978,1449 size=700x196
2026-12-02 11:26:23 UTC  CROP  P19 P19_c01.jpg scan_box=957,1432,1338,1619 size=700x344
2026-12-02 11:26:23 UTC  CROP  P20 P20_c01.jpg scan_box=473,1736,828,1827 size=700x179
2026-12-02 11:26:23 UTC  CROP  P23 P23_c01.jpg scan_box=395,1929,591,2011 size=700x293
2026-12-02 11:26:23 UTC  CROP  P25 P25_c01.jpg scan_box=426,2041,691,2161 size=700x317
2026-12-02 11:26:24 UTC  CROP  P28 P28_c01.jpg scan_box=837,2172,1111,2249 size=700x197
2026-12-02 11:26:24 UTC  CROP  P29 P29_c01.jpg scan_box=706,2240,939,2339 size=700x297
2026-12-02 11:26:24 UTC  CROP  P30 P30_c01.jpg scan_box=954,2264,1424,2350 size=700x128
2026-12-02 11:28:11 UTC  READINGS  places=20 letters=40 seen_sha256=f412f605f51de2a95a381278ac696919f535f81257d8bf8bb8f6835c569e5af6
2026-12-02 11:30:04 UTC  CROP  P19 P19_c02.jpg scan_box=163,1455,271,1531 size=700x493
2026-12-02 11:30:04 UTC  CROP  X01 X01_c01.jpg scan_box=1131,223,1282,268 size=700x209 on=G01
2026-12-02 11:32:27 UTC  APPLY  places=20 changed=8 page_sha256=ef706c8711c85f2b70f831a6bf1613203053c386d26fff22dac992de96cdf79c answers_sha256=63d79e9c0f92605d3063638dd88542cead34bf9bda6411dba82a529cf86b3e4c unknown_commands=0
2026-12-02 11:32:27 UTC  DONE  all conditions hold
2026-12-02 12:03:05 UTC  DONE  all conditions hold
2026-12-02 12:04:30 UTC  DONE  all conditions hold
```
