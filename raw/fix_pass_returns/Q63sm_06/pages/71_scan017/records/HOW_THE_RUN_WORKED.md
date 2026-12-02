# How the run worked: Q63sm_06_71_017

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q63sm_06_71_017

Page: cote 71, scan 17. Written by tools/done.py from out/progress.log, 2026-12-02 16:35:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 5 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 5 |
| low | 4 |
| medium | 8 |

Flags (out/flags.tsv): 7.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 16:02:33 UTC  PLACES  places=17 pictures=7 his=0 placed_by_map=31
2026-12-02 16:05:12 UTC  CROP  P03 P03_c01.jpg scan_box=338,121,409,219 size=507x700
2026-12-02 16:05:13 UTC  CROP  P07 P07_c01.jpg scan_box=668,39,1005,138 size=700x206
2026-12-02 16:05:13 UTC  CROP  P08 P08_c01.jpg scan_box=670,279,1002,457 size=700x375
2026-12-02 16:05:13 UTC  CROP  P10 P10_c01.jpg scan_box=1054,467,1249,558 size=700x327
2026-12-02 16:05:13 UTC  CROP  P11 P11_c01.jpg scan_box=1303,537,1475,625 size=700x358
2026-12-02 16:05:13 UTC  CROP  P12 P12_c01.jpg scan_box=205,549,1023,685 size=700x116
2026-12-02 16:05:14 UTC  CROP  P17 P17_c01.jpg scan_box=1230,777,1664,907 size=700x210
2026-12-02 16:05:14 UTC  CROP  P19 P19_c01.jpg scan_box=456,1011,818,1134 size=700x238 on=G03
2026-12-02 16:05:14 UTC  CROP  P19 P19_c02.jpg scan_box=335,1113,657,1255 size=700x309
2026-12-02 16:05:14 UTC  CROP  P20 P20_c01.jpg scan_box=815,1338,1133,1441 size=700x227
2026-12-02 16:05:14 UTC  CROP  P20 P20_c02.jpg scan_box=1274,1188,1644,1454 size=700x503
2026-12-02 16:05:15 UTC  CROP  P23 P23_c01.jpg scan_box=1348,1666,1657,1749 size=700x188
2026-12-02 16:05:15 UTC  CROP  P24 P24_c01.jpg scan_box=557,1718,777,1801 size=700x264
2026-12-02 16:05:15 UTC  CROP  P24 P24_c02.jpg scan_box=1011,1715,1474,1808 size=700x141
2026-12-02 16:05:15 UTC  CROP  P25 P25_c01.jpg scan_box=562,1776,706,1841 size=700x316
2026-12-02 16:05:15 UTC  CROP  P26 P26_c01.jpg scan_box=706,1770,904,1842 size=700x255
2026-12-02 16:05:16 UTC  CROP  P27 P27_c01.jpg scan_box=938,1784,1221,1849 size=700x161
2026-12-02 16:05:16 UTC  CROP  P29 P29_c01.jpg scan_box=1424,1830,1617,1896 size=700x239
2026-12-02 16:05:16 UTC  CROP  P34 P34_c01.jpg scan_box=506,2063,981,2155 size=700x136
2026-12-02 16:05:16 UTC  CROP  P35 P35_c01.jpg scan_box=942,2063,1173,2144 size=700x245
2026-12-02 16:05:16 UTC  CROP  P36 P36_c01.jpg scan_box=914,2161,1133,2238 size=700x246
2026-12-02 16:23:33 UTC  CROP  X01 X01_c01.jpg scan_box=305,2077,533,2184 size=700x329 on=G05
2026-12-02 16:25:19 UTC  READINGS  places=17 letters=25 seen_sha256=128e4e96e173a160a4b75ecead21c5601ce9d30767883929ceaac8da03e9cc45
2026-12-02 16:34:21 UTC  APPLY  places=17 changed=11 page_sha256=4adc263282258f9b7ba59addf91c8743e5cf235c2ad8980c75a9745077480673 answers_sha256=497bbc5852007834fdbf724ec260e533615951ab4f4668c31954eeb7ff2ae9af unknown_commands=0
2026-12-02 16:34:22 UTC  DONE  all conditions hold
2026-12-02 16:35:07 UTC  DONE  all conditions hold
```
