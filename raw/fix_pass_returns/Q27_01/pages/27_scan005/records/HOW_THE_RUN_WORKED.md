# How the run worked: Q27_01_27_005

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q27_01_27_005

Page: cote 27, scan 5. Written by tools/done.py from out/progress.log, 2026-12-02 09:04:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 5 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 11 |
| PAGE | 3 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 13 |
| low | 3 |
| medium | 8 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 16 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:33:43 UTC  PLACES  places=24 pictures=7 his=0 placed_by_map=33
2026-12-02 08:34:34 UTC  CROP  P03 P03_c01.jpg scan_box=610,174,963,269 size=700x188
2026-12-02 08:34:35 UTC  CROP  P05 P05_c01.jpg scan_box=471,267,803,347 size=700x169
2026-12-02 08:34:35 UTC  CROP  P06 P06_c01.jpg scan_box=1036,496,1234,556 size=700x212
2026-12-02 08:34:35 UTC  CROP  P07 P07_c01.jpg scan_box=234,545,698,619 size=700x112
2026-12-02 08:34:35 UTC  CROP  P08 P08_c01.jpg scan_box=1348,577,1438,624 size=700x366
2026-12-02 08:34:35 UTC  CROP  P09 P09_c01.jpg scan_box=416,675,515,761 size=700x608
2026-12-02 08:34:35 UTC  CROP  P10 P10_c01.jpg scan_box=882,707,992,760 size=700x337
2026-12-02 08:34:36 UTC  CROP  P11 P11_c01.jpg scan_box=1253,714,1331,763 size=700x440
2026-12-02 08:34:36 UTC  CROP  P12 P12_c01.jpg scan_box=293,934,345,994 size=607x700
2026-12-02 08:34:36 UTC  CROP  P14 P14_c01.jpg scan_box=742,1144,1190,1225 size=700x127
2026-12-02 08:34:36 UTC  CROP  P15 P15_c01.jpg scan_box=383,1307,523,1368 size=700x305
2026-12-02 08:34:36 UTC  CROP  P17 P17_c01.jpg scan_box=1173,1306,1335,1367 size=700x264
2026-12-02 08:34:36 UTC  CROP  P18 P18_c01.jpg scan_box=449,1381,642,1451 size=700x254
2026-12-02 08:34:36 UTC  CROP  P19 P19_c01.jpg scan_box=310,1443,450,1517 size=700x370
2026-12-02 08:34:37 UTC  CROP  P20 P20_c01.jpg scan_box=467,1446,663,1524 size=700x279
2026-12-02 08:34:37 UTC  CROP  P21 P21_c01.jpg scan_box=424,1594,938,1652 size=700x79
2026-12-02 08:34:37 UTC  CROP  P23 P23_c01.jpg scan_box=811,1656,1001,1732 size=700x280
2026-12-02 08:34:37 UTC  CROP  P24 P24_c01.jpg scan_box=404,1732,560,1815 size=700x372
2026-12-02 08:34:37 UTC  CROP  P26 P26_c01.jpg scan_box=562,1797,728,1872 size=700x316
2026-12-02 08:34:37 UTC  CROP  P29 P29_c01.jpg scan_box=474,2010,531,2059 size=700x602
2026-12-02 08:34:38 UTC  CROP  P30 P30_c01.jpg scan_box=602,2007,668,2062 size=700x583
2026-12-02 08:34:38 UTC  CROP  P31 P31_c01.jpg scan_box=739,2007,859,2069 size=700x362
2026-12-02 08:34:38 UTC  CROP  P32 P32_c01.jpg scan_box=909,2006,965,2065 size=664x700
2026-12-02 08:34:38 UTC  CROP  P33 P33_c01.jpg scan_box=1081,2008,1144,2070 size=700x689
2026-12-02 08:35:55 UTC  READINGS  places=24 letters=47 seen_sha256=443de0a07bcd669393fbe20019f2a987d65244525ef8d33b151e00005a56132d
2026-12-02 08:38:34 UTC  APPLY  places=24 changed=8 page_sha256=ba6c0461a10fa4385c02f1cf5d9570c6d32cd859cb2e6bac4b8089c8c0951596 answers_sha256=4d606b6f16d65589a8eeb4e615ed6e893ae329cc907cfb352a984ee5d66f43b5 unknown_commands=0
2026-12-02 08:38:34 UTC  DONE  all conditions hold
2026-12-02 08:57:40 UTC  APPLY  places=24 changed=8 page_sha256=ba6c0461a10fa4385c02f1cf5d9570c6d32cd859cb2e6bac4b8089c8c0951596 answers_sha256=f4b8160635b986ca3e21a4b9e470662c445bf216e01a43a4cbbc060da5788ae6 unknown_commands=0
2026-12-02 08:57:40 UTC  DONE  all conditions hold
2026-12-02 09:04:36 UTC  DONE  all conditions hold
```
