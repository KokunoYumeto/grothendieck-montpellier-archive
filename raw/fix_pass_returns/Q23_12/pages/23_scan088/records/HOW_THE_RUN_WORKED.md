# How the run worked: Q23_12_23_088

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q23_12_23_088

Page: cote 23, scan 88. Written by tools/done.py from out/progress.log, 2026-12-02 12:08:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 4 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 4 |
| SKELETON | 4 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 10 |
| low | 4 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 7 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:37:43 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=33
2026-12-02 11:39:22 UTC  CROP  P03 P03_c01.jpg scan_box=839,245,1239,319 size=700x130
2026-12-02 11:39:23 UTC  CROP  P04 P04_c01.jpg scan_box=1030,310,1290,397 size=700x234
2026-12-02 11:39:23 UTC  CROP  P05 P05_c01.jpg scan_box=964,402,1089,465 size=700x353
2026-12-02 11:39:23 UTC  CROP  P09 P09_c01.jpg scan_box=1389,488,1737,577 size=700x179
2026-12-02 11:39:23 UTC  CROP  P11 P11_c01.jpg scan_box=379,635,682,719 size=700x194
2026-12-02 11:39:23 UTC  CROP  P12 P12_c01.jpg scan_box=657,659,839,758 size=700x381
2026-12-02 11:39:23 UTC  CROP  P15 P15_c01.jpg scan_box=811,742,1177,814 size=700x138
2026-12-02 11:39:24 UTC  CROP  P16 P16_c01.jpg scan_box=1471,703,1705,795 size=700x275
2026-12-02 11:39:24 UTC  CROP  P17 P17_c01.jpg scan_box=860,810,963,875 size=700x442
2026-12-02 11:39:24 UTC  CROP  P21 P21_c01.jpg scan_box=1408,927,1643,1019 size=700x274
2026-12-02 11:39:24 UTC  CROP  P25 P25_c01.jpg scan_box=1197,1107,1479,1200 size=700x231
2026-12-02 11:39:25 UTC  CROP  P28 P28_c01.jpg scan_box=1203,1290,1303,1387 size=700x679
2026-12-02 11:39:25 UTC  CROP  P29 P29_c01.jpg scan_box=311,1391,409,1507 size=591x700
2026-12-02 11:39:25 UTC  CROP  P32 P32_c01.jpg scan_box=1437,1347,1564,1417 size=700x386
2026-12-02 11:39:25 UTC  CROP  P33 P33_c01.jpg scan_box=450,1956,618,2035 size=700x329
2026-12-02 11:39:25 UTC  CROP  P33 P33_c02.jpg scan_box=1008,1915,1152,1995 size=700x389
2026-12-02 11:39:25 UTC  CROP  P34 P34_c01.jpg scan_box=7,460,258,902 size=398x700 on=G02
2026-12-02 11:39:26 UTC  CROP  P34 P34_c02.jpg scan_box=0,865,172,1198 size=362x700 on=G03
2026-12-02 11:40:22 UTC  CROP  P33 P33_c03.jpg scan_box=497,2075,570,2136 size=700x585
2026-12-02 11:41:19 UTC  READINGS  places=17 letters=32 seen_sha256=5dc88af397ef3d9eb1e7649af6c4354556c76f0df5dee8271bcc9219d063b382
2026-12-02 11:42:47 UTC  CROP  X01 X01_c01.jpg scan_box=821,159,1162,238 size=700x162 on=G01
2026-12-02 11:42:48 UTC  CROP  X02 X02_c01.jpg scan_box=1347,396,1451,480 size=700x565 on=G02
2026-12-02 11:42:48 UTC  CROP  X03 X03_c01.jpg scan_box=0,2003,146,2184 size=565x700 on=page.jpg
2026-12-02 11:46:01 UTC  APPLY  places=17 changed=12 page_sha256=f8e0636a78f28d4730352cf95a20fe7ea6e9a6f0c9aadc3d9df1c650fdc00542 answers_sha256=12c333e4767826b8204ad4a7e9e470af447b4bcc5f21722a04549c8eda9981ef unknown_commands=0
2026-12-02 11:46:01 UTC  DONE  all conditions hold
2026-12-02 12:07:10 UTC  APPLY  places=17 changed=12 page_sha256=f8e0636a78f28d4730352cf95a20fe7ea6e9a6f0c9aadc3d9df1c650fdc00542 answers_sha256=12c333e4767826b8204ad4a7e9e470af447b4bcc5f21722a04549c8eda9981ef unknown_commands=0
2026-12-02 12:07:10 UTC  DONE  all conditions hold
2026-12-02 12:08:11 UTC  DONE  all conditions hold
```
