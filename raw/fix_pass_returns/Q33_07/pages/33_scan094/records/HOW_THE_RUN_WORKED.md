# How the run worked: Q33_07_33_094

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q33_07_33_094

Page: cote 33, scan 94. Written by tools/done.py from out/progress.log, 2026-12-02 13:04:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 3 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| PLAIN | 1 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 9 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:19:27 UTC  PLACES  places=16 pictures=4 his=0 placed_by_map=16
2026-12-02 12:20:48 UTC  CROP  P01 P01_c01.jpg scan_box=189,379,523,497 size=700x247
2026-12-02 12:20:48 UTC  CROP  P02 P02_c01.jpg scan_box=351,517,485,668 size=621x700
2026-12-02 12:20:48 UTC  CROP  P02 P02_c02.jpg scan_box=1264,504,1673,637 size=700x228
2026-12-02 12:20:48 UTC  CROP  P04 P04_c01.jpg scan_box=1373,640,1486,753 size=700x700
2026-12-02 12:20:48 UTC  CROP  P05 P05_c01.jpg scan_box=771,792,946,890 size=700x392
2026-12-02 12:20:49 UTC  CROP  P06 P06_c01.jpg scan_box=1092,740,1617,855 size=700x153
2026-12-02 12:20:49 UTC  CROP  P07 P07_c01.jpg scan_box=685,870,1362,950 size=700x83
2026-12-02 12:20:49 UTC  CROP  P08 P08_c01.jpg scan_box=334,970,479,1036 size=700x319
2026-12-02 12:20:49 UTC  CROP  P09 P09_c01.jpg scan_box=693,959,826,1024 size=700x342
2026-12-02 12:20:49 UTC  CROP  P10 P10_c01.jpg scan_box=238,1086,305,1153 size=700x700
2026-12-02 12:20:49 UTC  CROP  P11 P11_c01.jpg scan_box=233,1327,1009,1449 size=700x110
2026-12-02 12:20:50 UTC  CROP  P12 P12_c01.jpg scan_box=397,1538,1186,1646 size=700x96
2026-12-02 12:20:50 UTC  CROP  P13 P13_c01.jpg scan_box=1267,1556,1321,1622 size=573x700 on=G03
2026-12-02 12:20:50 UTC  CROP  P14 P14_c01.jpg scan_box=247,1685,497,1782 size=700x272 on=G03
2026-12-02 12:20:50 UTC  CROP  P15 P15_c01.jpg scan_box=218,1759,461,1875 size=700x334
2026-12-02 12:20:51 UTC  CROP  P16 P16_c01.jpg scan_box=437,1968,754,2092 size=700x274
2026-12-02 12:20:51 UTC  CROP  P17 P17_c01.jpg scan_box=62,1847,235,1939 size=700x372 on=G03
2026-12-02 12:21:48 UTC  CROP  P02 P02_c03.jpg scan_box=737,514,937,607 size=700x326
2026-12-02 12:21:48 UTC  CROP  P15 P15_c02.jpg scan_box=760,1751,976,1820 size=700x224
2026-12-02 12:22:31 UTC  READINGS  places=16 letters=31 seen_sha256=79648e8e552a83389cfa188e13039a3a4c8c42904270db1526b42460eed31fef
2026-12-02 12:24:48 UTC  CROP  X01 X01_c01.jpg scan_box=1231,211,1669,301 size=700x144 on=G01
2026-12-02 12:26:46 UTC  APPLY  places=16 changed=10 page_sha256=b638e972e449b25b5f373aeab43436a863283fb0f739419387e728ae16982cd3 answers_sha256=e41bb3f6318227ea486f70e06f7183ebd23468ab3e474386aef03ef74ea9d533 unknown_commands=0
2026-12-02 12:26:47 UTC  DONE  all conditions hold
2026-12-02 12:57:35 UTC  APPLY  places=16 changed=10 page_sha256=b638e972e449b25b5f373aeab43436a863283fb0f739419387e728ae16982cd3 answers_sha256=e41bb3f6318227ea486f70e06f7183ebd23468ab3e474386aef03ef74ea9d533 unknown_commands=0
2026-12-02 12:57:35 UTC  DONE  all conditions hold
2026-12-02 13:04:27 UTC  DONE  all conditions hold
```
