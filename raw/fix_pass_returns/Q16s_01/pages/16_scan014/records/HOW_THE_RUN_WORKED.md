# How the run worked: Q16s_01_16_014

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q16s_01_16_014

Page: cote 16, scan 14. Written by tools/done.py from out/progress.log, 2026-12-02 16:29:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 3 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 5 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 6 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 16:00:03 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=29
2026-12-02 16:01:51 UTC  CROP  P01 P01_c01.jpg scan_box=815,71,1029,179 size=700x353
2026-12-02 16:01:52 UTC  CROP  P01 P01_c02.jpg scan_box=802,181,1054,292 size=700x308
2026-12-02 16:01:52 UTC  CROP  P03 P03_c01.jpg scan_box=1102,363,1310,454 size=700x306
2026-12-02 16:01:52 UTC  CROP  P06 P06_c01.jpg scan_box=434,456,1041,567 size=700x128
2026-12-02 16:01:52 UTC  CROP  P21 P21_c01.jpg scan_box=778,1431,1123,1561 size=700x264
2026-12-02 16:01:52 UTC  CROP  P22 P22_c01.jpg scan_box=406,1674,909,1767 size=700x129
2026-12-02 16:01:52 UTC  CROP  P22 P22_c02.jpg scan_box=1067,1649,1227,1749 size=700x438
2026-12-02 16:01:53 UTC  CROP  P23 P23_c01.jpg scan_box=736,1772,885,1861 size=700x418
2026-12-02 16:01:53 UTC  CROP  P24 P24_c01.jpg scan_box=1080,1727,1218,1809 size=700x416
2026-12-02 16:01:53 UTC  CROP  P25 P25_c01.jpg scan_box=1224,1736,1358,1836 size=700x522
2026-12-02 16:01:53 UTC  CROP  P26 P26_c01.jpg scan_box=775,1875,981,1956 size=700x275
2026-12-02 16:01:53 UTC  CROP  P27 P27_c01.jpg scan_box=1015,1874,1133,1934 size=700x356
2026-12-02 16:01:54 UTC  CROP  P28 P28_c01.jpg scan_box=1252,1842,1330,1924 size=666x700
2026-12-02 16:01:54 UTC  CROP  P29 P29_c01.jpg scan_box=1327,1838,1457,1936 size=700x528
2026-12-02 16:01:54 UTC  CROP  P30 P30_c01.jpg scan_box=18,443,243,625 size=700x566 on=G01
2026-12-02 16:03:36 UTC  CROP  P24 P24_c02.jpg scan_box=1201,1186,1534,1320 size=700x282 on=G03
2026-12-02 16:03:36 UTC  CROP  P29 P29_c02.jpg scan_box=1286,1944,1457,2034 size=700x368
2026-12-02 16:05:13 UTC  READINGS  places=13 letters=21 seen_sha256=5411e34da3b1786a2b08e80f48c79099a7fbc9f7a882f9249ee8e5043c0ec6b5
2026-12-02 16:27:50 UTC  APPLY  places=13 changed=6 page_sha256=4a786128948877058127bec5e28488dfce567f12bd223420a2fd6e6d6225221f answers_sha256=139b964f85aba250b28568aab85e5dedd42dcb648932b82ddea9a0793b3cd1e4 unknown_commands=0
2026-12-02 16:27:50 UTC  DONE  all conditions hold
2026-12-02 16:29:13 UTC  DONE  all conditions hold
```
