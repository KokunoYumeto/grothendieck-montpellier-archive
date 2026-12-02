# How the run worked: P84_06_84_033

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P84_06_84_033

Page: cote 84, scan 33. Written by tools/done.py from out/progress.log, 2026-12-02 08:19:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 31 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 34 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

31 places listed.

| by choice | places |
|---|---|
| a letter | 19 |
| mine | 4 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 7 |
| SENSE | 3 |
| SKELETON | 8 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 18 |
| low | 2 |
| medium | 11 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 17 |
| kept, without a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:12:10 UTC  PLACES  places=31 pictures=7 his=0 placed_by_map=35
2026-12-02 08:13:14 UTC  CROP  P03 P03_c01.jpg scan_box=283,144,506,262 size=700x370
2026-12-02 08:13:14 UTC  CROP  P03 P03_c02.jpg scan_box=700,136,924,230 size=700x294
2026-12-02 08:13:15 UTC  CROP  P07 P07_c01.jpg scan_box=557,445,702,526 size=700x391
2026-12-02 08:13:15 UTC  CROP  P07 P07_c02.jpg scan_box=1082,401,1458,497 size=700x179
2026-12-02 08:13:15 UTC  CROP  P08 P08_c01.jpg scan_box=372,558,458,625 size=700x545
2026-12-02 08:13:15 UTC  CROP  P10 P10_c01.jpg scan_box=237,662,350,756 size=700x582
2026-12-02 08:13:15 UTC  CROP  P11 P11_c01.jpg scan_box=1101,580,1185,647 size=700x558
2026-12-02 08:13:15 UTC  CROP  P12 P12_c01.jpg scan_box=1250,591,1329,660 size=700x611
2026-12-02 08:13:15 UTC  CROP  P13 P13_c01.jpg scan_box=1366,556,1581,649 size=700x303
2026-12-02 08:13:16 UTC  CROP  P15 P15_c01.jpg scan_box=779,718,902,799 size=700x461
2026-12-02 08:13:16 UTC  CROP  P18 P18_c01.jpg scan_box=617,1070,765,1188 size=700x558
2026-12-02 08:13:16 UTC  CROP  P18 P18_c02.jpg scan_box=858,1072,1032,1162 size=700x362
2026-12-02 08:13:16 UTC  CROP  P18 P18_c03.jpg scan_box=1125,1059,1340,1147 size=700x287
2026-12-02 08:13:16 UTC  CROP  P19 P19_c01.jpg scan_box=246,1249,391,1345 size=700x463
2026-12-02 08:13:16 UTC  CROP  P20 P20_c01.jpg scan_box=839,1230,1063,1303 size=700x228
2026-12-02 08:13:16 UTC  CROP  P21 P21_c01.jpg scan_box=577,1355,845,1453 size=700x256
2026-12-02 08:13:16 UTC  CROP  P23 P23_c01.jpg scan_box=243,1491,448,1564 size=700x249
2026-12-02 08:13:17 UTC  CROP  P24 P24_c01.jpg scan_box=1196,1378,1337,1487 size=700x541
2026-12-02 08:13:17 UTC  CROP  P26 P26_c01.jpg scan_box=651,1582,804,1662 size=700x366
2026-12-02 08:13:17 UTC  CROP  P28 P28_c01.jpg scan_box=322,1858,552,1952 size=700x286
2026-12-02 08:13:17 UTC  CROP  P30 P30_c01.jpg scan_box=552,1943,859,2042 size=700x226
2026-12-02 08:13:17 UTC  CROP  P30 P30_c02.jpg scan_box=892,1935,1352,2022 size=700x132
2026-12-02 08:13:17 UTC  CROP  P32 P32_c01.jpg scan_box=513,2059,698,2144 size=700x322
2026-12-02 08:13:18 UTC  CROP  P33 P33_c01.jpg scan_box=449,2154,531,2226 size=700x615
2026-12-02 08:13:18 UTC  CROP  P34 P34_c01.jpg scan_box=593,2209,874,2304 size=700x237
2026-12-02 08:13:18 UTC  CROP  P34 P34_c02.jpg scan_box=905,2185,1211,2287 size=700x233
2026-12-02 08:13:18 UTC  CROP  P35 P35_c01.jpg scan_box=577,2280,835,2352 size=700x195
2026-12-02 08:13:18 UTC  CROP  P35 P35_c02.jpg scan_box=838,2267,1117,2351 size=700x211
2026-12-02 08:13:18 UTC  CROP  P36 P36_c01.jpg scan_box=12,259,496,659 size=700x579 on=page.jpg
2026-12-02 08:13:18 UTC  CROP  P36 P36_c02.jpg scan_box=0,479,468,971 size=666x700 on=page.jpg
2026-12-02 08:14:49 UTC  CROP  P36 P36_c03.jpg scan_box=261,462,576,649 size=700x416 on=G02
2026-12-02 08:14:49 UTC  CROP  P14 P14_c01.jpg scan_box=230,747,636,856 size=700x188
2026-12-02 08:14:50 UTC  CROP  P05 P05_c01.jpg scan_box=354,344,552,434 size=700x318
2026-12-02 08:14:50 UTC  CROP  P31 P31_c01.jpg scan_box=207,2050,382,2163 size=700x452
2026-12-02 08:15:46 UTC  READINGS  places=31 letters=62 seen_sha256=1b7a1a5eac8aaa0b21f650f1234c160f95b532ca34e4d501ffc7a493f2e457fb
2026-12-02 08:19:38 UTC  APPLY  places=31 changed=8 page_sha256=c50262c8354d10fe3d57ba6070066c785f94b48277bd7fc9828a17e00fbfcdaa answers_sha256=84a77bd019d18dd371f1a703e1c77cc6cf603e7ea14d8b7904f4988bfd342d3b unknown_commands=0
2026-12-02 08:19:38 UTC  DONE  all conditions hold
```
