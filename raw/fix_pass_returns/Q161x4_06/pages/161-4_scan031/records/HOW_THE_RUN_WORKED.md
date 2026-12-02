# How the run worked: Q161x4_06_161-4_031

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x4_06_161-4_031

Page: cote 161-4, scan 31. Written by tools/done.py from out/progress.log, 2026-12-02 08:58:23 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 6 |
| SKELETON | 4 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 12 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:35:10 UTC  PLACES  places=17 pictures=6 his=0 placed_by_map=20
2026-12-02 08:36:52 UTC  CROP  P01 P01_c01.jpg scan_box=864,48,1111,141 size=700x264
2026-12-02 08:36:52 UTC  CROP  P01 P01_c02.jpg scan_box=1147,50,1665,140 size=700x122
2026-12-02 08:36:53 UTC  CROP  P02 P02_c01.jpg scan_box=252,136,587,199 size=700x132
2026-12-02 08:36:53 UTC  CROP  P03 P03_c01.jpg scan_box=558,254,870,318 size=700x144
2026-12-02 08:36:53 UTC  CROP  P05 P05_c01.jpg scan_box=544,319,773,391 size=700x220
2026-12-02 08:36:53 UTC  CROP  P06 P06_c01.jpg scan_box=259,382,420,455 size=700x317
2026-12-02 08:36:53 UTC  CROP  P07 P07_c01.jpg scan_box=924,480,1274,621 size=700x282
2026-12-02 08:36:54 UTC  CROP  P07 P07_c02.jpg scan_box=1301,464,1706,617 size=700x264
2026-12-02 08:36:54 UTC  CROP  P08 P08_c01.jpg scan_box=874,628,1559,698 size=700x72
2026-12-02 08:36:54 UTC  CROP  P09 P09_c01.jpg scan_box=793,800,906,881 size=700x502
2026-12-02 08:36:54 UTC  CROP  P10 P10_c01.jpg scan_box=1138,774,1277,844 size=700x353
2026-12-02 08:36:54 UTC  CROP  P12 P12_c01.jpg scan_box=613,1053,841,1132 size=700x243
2026-12-02 08:36:55 UTC  CROP  P13 P13_c01.jpg scan_box=1058,1225,1308,1318 size=700x260
2026-12-02 08:36:55 UTC  CROP  P14 P14_c01.jpg scan_box=1406,1234,1558,1303 size=700x318 on=G04
2026-12-02 08:36:55 UTC  CROP  P15 P15_c01.jpg scan_box=1135,1357,1318,1470 size=700x432
2026-12-02 08:36:55 UTC  CROP  P15 P15_c02.jpg scan_box=1143,1467,1430,1557 size=700x220
2026-12-02 08:36:56 UTC  CROP  P16 P16_c01.jpg scan_box=1032,1685,1236,1765 size=700x275
2026-12-02 08:36:56 UTC  CROP  P19 P19_c01.jpg scan_box=1135,1872,1413,2055 size=700x461
2026-12-02 08:36:56 UTC  CROP  P19 P19_c02.jpg scan_box=1198,2045,1705,2196 size=700x208
2026-12-02 08:36:56 UTC  CROP  P21 P21_c01.jpg scan_box=31,806,285,923 size=700x322 on=G03
2026-12-02 08:36:57 UTC  CROP  P22 P22_c01.jpg scan_box=22,936,295,1195 size=700x664 on=G03
2026-12-02 08:36:57 UTC  CROP  X01 X01_c01.jpg scan_box=1271,1781,1392,1859 size=700x451 on=G05
2026-12-02 08:37:26 UTC  CROP  P09 P09_c02.jpg scan_box=557,795,614,876 size=493x700 on=G03
2026-12-02 08:38:45 UTC  READINGS  places=17 letters=34 seen_sha256=7b0d1ec9bf9cf7b1cbd93fd21cfe6d1ba64cabc3d1e9aaf823e31a64790cc072
2026-12-02 08:40:56 UTC  CROP  X02 X02_c01.jpg scan_box=306,733,471,808 size=700x318 on=G03
2026-12-02 08:42:10 UTC  APPLY  places=17 changed=7 page_sha256=0eb9529b79f76ac6c92e695bae24a1516e22ec3c84de874331ed65eec827b1a7 answers_sha256=0778393e28a0e3ac572e96ad47ec0fe9bef42833d5b6d95e102e5967d62fc7c4 unknown_commands=0
2026-12-02 08:42:10 UTC  DONE  all conditions hold
2026-12-02 08:57:47 UTC  DONE  all conditions hold
2026-12-02 08:58:23 UTC  DONE  all conditions hold
```
