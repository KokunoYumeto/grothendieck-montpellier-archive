# How the run worked: Q98_03_98_024

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q98_03_98_024

Page: cote 98, scan 24. Written by tools/done.py from out/progress.log, 2026-12-02 12:44:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 7 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 8 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 19 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 12 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:00:19 UTC  PLACES  places=25 pictures=7 his=0 placed_by_map=29
2026-12-02 12:03:25 UTC  CROP  P01 P01_c01.jpg scan_box=166,35,236,235 size=245x700
2026-12-02 12:03:26 UTC  CROP  P02 P02_c01.jpg scan_box=178,103,233,232 size=298x700
2026-12-02 12:03:26 UTC  CROP  P03 P03_c01.jpg scan_box=167,168,242,358 size=276x700
2026-12-02 12:03:26 UTC  CROP  P04 P04_c01.jpg scan_box=313,87,651,192 size=700x217
2026-12-02 12:03:26 UTC  CROP  P05 P05_c01.jpg scan_box=876,190,1253,281 size=700x169
2026-12-02 12:03:27 UTC  CROP  P06 P06_c01.jpg scan_box=172,521,261,799 size=224x700 on=G02
2026-12-02 12:03:27 UTC  CROP  P07 P07_c01.jpg scan_box=882,635,1281,733 size=700x172
2026-12-02 12:03:27 UTC  CROP  P09 P09_c01.jpg scan_box=1501,774,1653,857 size=700x382
2026-12-02 12:03:27 UTC  CROP  P12 P12_c01.jpg scan_box=171,906,260,1256 size=178x700
2026-12-02 12:03:27 UTC  CROP  P13 P13_c01.jpg scan_box=421,865,492,951 size=578x700
2026-12-02 12:03:28 UTC  CROP  P14 P14_c01.jpg scan_box=417,865,704,1014 size=700x363
2026-12-02 12:03:28 UTC  CROP  P15 P15_c01.jpg scan_box=1231,1063,1553,1170 size=700x233
2026-12-02 12:03:28 UTC  CROP  P19 P19_c01.jpg scan_box=1199,1379,1579,1440 size=700x112
2026-12-02 12:03:28 UTC  CROP  P22 P22_c01.jpg scan_box=125,1240,526,1307 size=700x117
2026-12-02 12:03:29 UTC  CROP  P23 P23_c01.jpg scan_box=913,1286,1118,1350 size=700x219
2026-12-02 12:03:29 UTC  CROP  P24 P24_c01.jpg scan_box=447,1359,832,1434 size=700x136
2026-12-02 12:03:29 UTC  CROP  P28 P28_c01.jpg scan_box=674,1601,887,1679 size=700x256
2026-12-02 12:03:29 UTC  CROP  P30 P30_c01.jpg scan_box=175,1886,325,2151 size=396x700 on=page.jpg
2026-12-02 12:03:30 UTC  CROP  P31 P31_c01.jpg scan_box=1044,2002,1315,2094 size=700x238
2026-12-02 12:03:30 UTC  CROP  P33 P33_c01.jpg scan_box=25,412,262,641 size=700x676 on=G01
2026-12-02 12:03:31 UTC  CROP  P35 P35_c01.jpg scan_box=70,1764,400,1926 size=700x344 on=G06
2026-12-02 12:03:31 UTC  CROP  P36 P36_c01.jpg scan_box=297,1811,509,1992 size=700x598 on=G06
2026-12-02 12:03:31 UTC  CROP  P37 P37_c01.jpg scan_box=291,1844,356,1899 size=700x592 on=G06
2026-12-02 12:03:32 UTC  CROP  P30 P30_c02.jpg scan_box=571,1876,770,1942 size=700x232 on=G06
2026-12-02 12:05:20 UTC  READINGS  places=25 letters=49 seen_sha256=a14e219a85c061878df494050fdb892c53589f79bc1012863af01d39646dcebd
2026-12-02 12:08:01 UTC  CROP  P07 P07_c02.jpg scan_box=342,640,679,761 size=700x251
2026-12-02 12:08:01 UTC  CROP  P15 P15_c02.jpg scan_box=422,1053,749,1166 size=700x242
2026-12-02 12:08:01 UTC  CROP  P31 P31_c02.jpg scan_box=492,2012,791,2104 size=700x215
2026-12-02 12:08:02 UTC  CROP  P26 P26_c01.jpg scan_box=799,1469,1048,1536 size=700x188
2026-12-02 12:17:11 UTC  CROP  X01 X01_c01.jpg scan_box=174,80,231,191 size=359x700 on=G01
2026-12-02 12:17:12 UTC  CROP  X02 X02_c01.jpg scan_box=665,1600,884,1680 size=700x256 on=G05
2026-12-02 12:17:12 UTC  CROP  X03 X03_c01.jpg scan_box=779,1874,989,1966 size=700x307 on=G06
2026-12-02 12:19:33 UTC  APPLY  places=25 changed=15 page_sha256=9e84340ac13b2791b1dc4e167cbadf481504d89ce791ac299fb860c98271b564 answers_sha256=7bd8542afbfdecb29a3b65d94011b10d8eff8c9098cbfdbd23370cf7e75a929e unknown_commands=0
2026-12-02 12:19:33 UTC  DONE  all conditions hold
2026-12-02 12:40:28 UTC  APPLY  places=25 changed=15 page_sha256=9e84340ac13b2791b1dc4e167cbadf481504d89ce791ac299fb860c98271b564 answers_sha256=9e2ea51a87275f52d83840d7ef44371ddb9ff413a474c523718059e327cba588 unknown_commands=0
2026-12-02 12:40:29 UTC  DONE  all conditions hold
2026-12-02 12:44:12 UTC  DONE  all conditions hold
```
