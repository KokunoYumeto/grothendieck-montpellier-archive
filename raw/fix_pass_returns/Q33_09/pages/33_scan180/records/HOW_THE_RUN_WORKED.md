# How the run worked: Q33_09_33_180

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q33_09_33_180

Page: cote 33, scan 180. Written by tools/done.py from out/progress.log, 2026-12-02 14:17:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:36:01 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=6
2026-12-02 13:37:58 UTC  CROP  P01 P01_c01.jpg scan_box=312,147,726,364 size=700x367
2026-12-02 13:37:58 UTC  CROP  P01 P01_c02.jpg scan_box=778,147,1205,362 size=700x352
2026-12-02 13:37:58 UTC  CROP  P01 P01_c03.jpg scan_box=507,593,800,838 size=700x585
2026-12-02 13:37:58 UTC  CROP  P02 P02_c01.jpg scan_box=139,932,407,1030 size=700x256
2026-12-02 13:37:58 UTC  CROP  P02 P02_c02.jpg scan_box=496,916,879,1032 size=700x212
2026-12-02 13:37:58 UTC  CROP  P04 P04_c01.jpg scan_box=296,1221,806,1327 size=700x145
2026-12-02 13:37:58 UTC  CROP  P05 P05_c01.jpg scan_box=586,1322,996,1436 size=700x195
2026-12-02 13:37:59 UTC  CROP  P06 P06_c01.jpg scan_box=458,1504,787,1715 size=700x449
2026-12-02 13:37:59 UTC  CROP  P07 P07_c01.jpg scan_box=828,1695,1168,1775 size=700x165
2026-12-02 13:37:59 UTC  CROP  P08 P08_c01.jpg scan_box=828,1820,1159,1905 size=700x180
2026-12-02 13:37:59 UTC  CROP  P09 P09_c01.jpg scan_box=860,1879,1097,1969 size=700x266 on=G03
2026-12-02 13:37:59 UTC  CROP  P10 P10_c01.jpg scan_box=754,1940,1370,2037 size=700x110 on=G03
2026-12-02 13:37:59 UTC  CROP  P12 P12_c01.jpg scan_box=1251,496,1570,684 size=700x413 on=G01
2026-12-02 13:39:59 UTC  CROP  P12 P12_c02.jpg scan_box=1062,865,1479,1013 size=700x248 on=G02
2026-12-02 13:39:59 UTC  CROP  P12 P12_c03.jpg scan_box=1174,1006,1582,1149 size=700x245 on=G02
2026-12-02 13:40:53 UTC  READINGS  places=10 letters=19 seen_sha256=59ce1f017a94f68686d53f4370d5bb8f43ed77757c8e96eae52e443da3cf53cc
2026-12-02 13:44:37 UTC  CROP  X01 X01_c01.jpg scan_box=259,454,456,568 size=700x405 on=G01
2026-12-02 13:48:32 UTC  APPLY  places=10 changed=7 page_sha256=32d55e202ecab50de0350ee5900afe5191d667d0d517c7a929316cfb3707e8e4 answers_sha256=07c2f3d1dcfa9748e73767f5ceea8ddce4a0015277ad96932533eb5430c8eebc unknown_commands=0
2026-12-02 13:48:32 UTC  DONE  all conditions hold
2026-12-02 13:54:08 UTC  DONE  all conditions hold
2026-12-02 14:17:52 UTC  DONE  all conditions hold
```
