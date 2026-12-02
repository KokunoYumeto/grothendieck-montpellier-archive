# How the run worked: P78_11_78_056

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P78_11_78_056

Page: cote 78, scan 56. Written by tools/done.py from out/progress.log, 2026-12-02 08:23:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| SKELETON | 5 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 14 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 14 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-01 18:43:31 UTC  PLACES  places=22 pictures=5 his=0 placed_by_map=26
2026-12-02 07:58:43 UTC  CROP  P01 P01_c01.jpg scan_box=523,75,987,181 size=700x160
2026-12-02 07:58:43 UTC  CROP  P02 P02_c01.jpg scan_box=557,244,1004,343 size=700x155
2026-12-02 07:58:44 UTC  CROP  P02 P02_c02.jpg scan_box=1172,242,1274,333 size=700x625
2026-12-02 07:58:44 UTC  CROP  P03 P03_c01.jpg scan_box=227,406,915,474 size=700x69
2026-12-02 07:58:44 UTC  CROP  P04 P04_c01.jpg scan_box=339,465,878,557 size=700x119
2026-12-02 07:58:44 UTC  CROP  P07 P07_c01.jpg scan_box=603,590,850,667 size=700x218
2026-12-02 07:58:44 UTC  CROP  P08 P08_c01.jpg scan_box=557,641,942,798 size=700x285
2026-12-02 07:58:44 UTC  CROP  P08 P08_c02.jpg scan_box=1273,634,1661,785 size=700x272
2026-12-02 07:58:44 UTC  CROP  P09 P09_c01.jpg scan_box=236,783,557,853 size=700x153
2026-12-02 07:58:45 UTC  CROP  P10 P10_c01.jpg scan_box=1100,834,1439,934 size=700x206 on=G03
2026-12-02 07:58:45 UTC  CROP  P11 P11_c01.jpg scan_box=568,1020,1072,1135 size=700x160
2026-12-02 07:58:45 UTC  CROP  P11 P11_c02.jpg scan_box=799,1110,1071,1239 size=700x332
2026-12-02 07:58:45 UTC  CROP  P12 P12_c01.jpg scan_box=806,1257,1178,1390 size=700x250
2026-12-02 07:58:45 UTC  CROP  P15 P15_c01.jpg scan_box=1164,1327,1275,1387 size=700x378
2026-12-02 07:58:45 UTC  CROP  P16 P16_c01.jpg scan_box=247,1508,603,1664 size=700x307 on=page.jpg
2026-12-02 07:58:45 UTC  CROP  P18 P18_c01.jpg scan_box=438,1754,653,1836 size=700x267 on=G05
2026-12-02 07:58:45 UTC  CROP  P20 P20_c01.jpg scan_box=492,2226,771,2313 size=700x218
2026-12-02 07:58:46 UTC  CROP  P20 P20_c02.jpg scan_box=900,2203,1511,2297 size=700x108
2026-12-02 07:58:46 UTC  CROP  P22 P22_c01.jpg scan_box=285,2276,510,2351 size=700x233
2026-12-02 07:58:46 UTC  CROP  P26 P26_c01.jpg scan_box=1177,2284,1549,2352 size=700x128
2026-12-02 07:58:46 UTC  CROP  P27 P27_c01.jpg scan_box=15,454,395,642 size=700x346 on=page.jpg
2026-12-02 07:58:46 UTC  CROP  P27 P27_c02.jpg scan_box=11,614,395,830 size=700x394 on=page.jpg
2026-12-02 08:00:12 UTC  CROP  P16 P16_c02.jpg scan_box=574,1516,1022,1656 size=700x219 on=page.jpg
2026-12-02 08:00:12 UTC  CROP  P20 P20_c03.jpg scan_box=610,2242,778,2346 size=700x433 on=page.jpg
2026-12-02 08:00:13 UTC  CROP  P24 P24_c01.jpg scan_box=789,2274,1132,2352 size=700x159
2026-12-02 08:00:13 UTC  CROP  P26 P26_c02.jpg scan_box=1205,2238,1676,2342 size=700x155 on=page.jpg
2026-12-02 08:00:13 UTC  CROP  P10 P10_c02.jpg scan_box=554,836,1087,957 size=700x159 on=G03
2026-12-02 08:02:08 UTC  READINGS  places=22 letters=44 seen_sha256=fc75556774449241cf2c114f184d86977afcbc70b357183dbd8e12e680a5f8a2
2026-12-02 08:04:03 UTC  CROP  P22 P22_c02.jpg scan_box=355,2293,432,2342 size=700x445
2026-12-02 08:05:39 UTC  APPLY  places=22 changed=4 page_sha256=3f0935e566741402c2966f8e253614be8f49b718a283b47cb451efbb18b56e20 answers_sha256=30eb80046730951fa2a5cd48bc8da3ff85e2324a8b0e36338fc75257512a4814 unknown_commands=0
2026-12-02 08:05:39 UTC  DONE  all conditions hold
2026-12-02 08:23:32 UTC  DONE  all conditions hold
```
