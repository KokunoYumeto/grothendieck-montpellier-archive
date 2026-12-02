# How the run worked: Q138_03_138_015

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q138_03_138_015

Page: cote 138, scan 15. Written by tools/done.py from out/progress.log, 2026-12-02 13:35:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 21 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 5 |
| SENSE | 2 |
| SKELETON | 6 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 20 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 21 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:51:11 UTC  PLACES  places=26 pictures=6 his=0 placed_by_map=39
2026-12-02 12:53:33 UTC  CROP  P02 P02_c01.jpg scan_box=138,134,652,190 size=700x76
2026-12-02 12:53:34 UTC  CROP  P05 P05_c01.jpg scan_box=221,293,298,360 size=700x609
2026-12-02 12:53:34 UTC  CROP  P09 P09_c01.jpg scan_box=793,678,1122,774 size=700x204
2026-12-02 12:53:34 UTC  CROP  P11 P11_c01.jpg scan_box=624,787,703,835 size=700x425
2026-12-02 12:53:34 UTC  CROP  P12 P12_c01.jpg scan_box=249,855,906,940 size=700x91
2026-12-02 12:53:35 UTC  CROP  P13 P13_c01.jpg scan_box=733,887,1003,938 size=700x132
2026-12-02 12:53:35 UTC  CROP  P14 P14_c01.jpg scan_box=1123,883,1201,930 size=700x422
2026-12-02 12:53:35 UTC  CROP  P15 P15_c01.jpg scan_box=420,965,556,1037 size=700x371
2026-12-02 12:53:35 UTC  CROP  P16 P16_c01.jpg scan_box=633,964,945,1041 size=700x173
2026-12-02 12:53:36 UTC  CROP  P18 P18_c01.jpg scan_box=1233,966,1346,1020 size=700x335
2026-12-02 12:53:36 UTC  CROP  P19 P19_c01.jpg scan_box=1246,1021,1651,1115 size=700x162
2026-12-02 12:53:36 UTC  CROP  P20 P20_c01.jpg scan_box=624,1195,709,1274 size=700x651
2026-12-02 12:53:36 UTC  CROP  P21 P21_c01.jpg scan_box=816,1217,881,1265 size=700x517
2026-12-02 12:53:37 UTC  CROP  P26 P26_c01.jpg scan_box=825,1420,1026,1550 size=700x453
2026-12-02 12:53:37 UTC  CROP  P28 P28_c01.jpg scan_box=538,1611,684,1713 size=700x489
2026-12-02 12:53:37 UTC  CROP  P30 P30_c01.jpg scan_box=524,1707,713,1796 size=700x330
2026-12-02 12:53:37 UTC  CROP  P32 P32_c01.jpg scan_box=1467,1810,1653,1916 size=700x399
2026-12-02 12:53:38 UTC  CROP  P33 P33_c01.jpg scan_box=715,1897,807,2029 size=488x700
2026-12-02 12:53:38 UTC  CROP  P34 P34_c01.jpg scan_box=680,2065,783,2199 size=538x700
2026-12-02 12:53:38 UTC  CROP  P35 P35_c01.jpg scan_box=230,2222,360,2284 size=700x334
2026-12-02 12:53:38 UTC  CROP  P36 P36_c01.jpg scan_box=756,2209,847,2309 size=637x700
2026-12-02 12:53:39 UTC  CROP  P37 P37_c01.jpg scan_box=1473,2224,1619,2271 size=700x225
2026-12-02 12:53:39 UTC  CROP  P38 P38_c01.jpg scan_box=225,2301,409,2344 size=700x164
2026-12-02 12:53:39 UTC  CROP  P39 P39_c01.jpg scan_box=538,2287,620,2346 size=700x504
2026-12-02 12:53:39 UTC  CROP  P40 P40_c01.jpg scan_box=223,1773,417,1967 size=700x700 on=G05
2026-12-02 12:54:24 UTC  CROP  P32 P32_c02.jpg scan_box=1302,1904,1644,2011 size=700x219
2026-12-02 12:54:25 UTC  CROP  P40 P40_c02.jpg scan_box=19,2256,132,2348 size=700x570 on=page.jpg
2026-12-02 12:55:10 UTC  CROP  P32 P32_c03.jpg scan_box=1411,1870,1474,1947 size=573x700
2026-12-02 12:55:10 UTC  CROP  P33 P33_c02.jpg scan_box=846,1891,1003,2011 size=700x535
2026-12-02 12:56:19 UTC  READINGS  places=26 letters=52 seen_sha256=27bea6c78228d40209a09a6ddc157792103330bf668f5378f5f67f5e89d71a05
2026-12-02 12:59:27 UTC  CROP  X01 X01_c01.jpg scan_box=967,964,1203,1044 size=700x237 on=G03
2026-12-02 13:01:35 UTC  APPLY  places=26 changed=5 page_sha256=616f2bbbcf462143d9e83a3786390a2c7eeae0758c4a5bd51ce8da26fac282be answers_sha256=61ba89a18eee356958354c6b907d9fcc465dd83a561ce0e3e36ee52c6f5caa1b unknown_commands=0
2026-12-02 13:01:35 UTC  DONE  all conditions hold
2026-12-02 13:32:35 UTC  DONE  all conditions hold
2026-12-02 13:35:49 UTC  DONE  all conditions hold
```
