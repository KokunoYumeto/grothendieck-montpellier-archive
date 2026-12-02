# How the run worked: Q132_03_132_018

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q132_03_132_018

Page: cote 132, scan 18. Written by tools/done.py from out/progress.log, 2026-12-02 09:55:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 2 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 10 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 2 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:22:48 UTC  PLACES  places=18 pictures=6 his=0 placed_by_map=21
2026-12-02 09:30:37 UTC  CROP  P01 P01_c01.jpg scan_box=723,45,975,247 size=700x561
2026-12-02 09:30:37 UTC  CROP  P05 P05_c01.jpg scan_box=1393,175,1502,300 size=610x700
2026-12-02 09:30:37 UTC  CROP  P06 P06_c01.jpg scan_box=269,270,495,326 size=700x173
2026-12-02 09:30:37 UTC  CROP  P09 P09_c01.jpg scan_box=1012,293,1251,368 size=700x220
2026-12-02 09:30:38 UTC  CROP  P10 P10_c01.jpg scan_box=601,505,966,596 size=700x175 on=G02
2026-12-02 09:30:38 UTC  CROP  P11 P11_c01.jpg scan_box=307,615,836,859 size=700x323 on=G02
2026-12-02 09:30:38 UTC  CROP  P11 P11_c02.jpg scan_box=513,778,815,951 size=700x401 on=G02
2026-12-02 09:30:38 UTC  CROP  P12 P12_c01.jpg scan_box=713,947,987,1039 size=700x235 on=G02
2026-12-02 09:31:06 UTC  CROP  P13 P13_c01.jpg scan_box=952,549,1468,906 size=700x484
2026-12-02 09:31:06 UTC  CROP  P13 P13_c02.jpg scan_box=1040,896,1401,1116 size=700x427
2026-12-02 09:31:06 UTC  CROP  P14 P14_c01.jpg scan_box=143,1167,792,1601 size=700x468
2026-12-02 09:31:06 UTC  CROP  P14 P14_c02.jpg scan_box=226,1166,686,1287 size=700x184
2026-12-02 09:31:06 UTC  CROP  P15 P15_c01.jpg scan_box=835,1190,1366,1650 size=700x606 on=G03
2026-12-02 09:31:06 UTC  CROP  P16 P16_c01.jpg scan_box=440,1665,1117,1757 size=700x95
2026-12-02 09:31:06 UTC  CROP  P16 P16_c02.jpg scan_box=1108,1665,1599,2035 size=700x527
2026-12-02 09:31:07 UTC  CROP  P17 P17_c01.jpg scan_box=38,1733,458,1977 size=700x407 on=G04
2026-12-02 09:32:00 UTC  CROP  P18 P18_c01.jpg scan_box=298,2027,427,2109 size=700x445
2026-12-02 09:32:00 UTC  CROP  P18 P18_c02.jpg scan_box=663,2024,816,2108 size=700x384
2026-12-02 09:32:00 UTC  CROP  P20 P20_c01.jpg scan_box=321,2127,557,2202 size=700x222
2026-12-02 09:32:00 UTC  CROP  P21 P21_c01.jpg scan_box=355,2192,614,2284 size=700x249
2026-12-02 09:32:00 UTC  CROP  P21 P21_c02.jpg scan_box=1026,2175,1398,2253 size=700x147
2026-12-02 09:32:01 UTC  CROP  P22 P22_c01.jpg scan_box=26,35,450,297 size=700x433
2026-12-02 09:32:01 UTC  CROP  P22 P22_c02.jpg scan_box=26,231,250,622 size=401x700
2026-12-02 09:32:01 UTC  CROP  P22 P22_c03.jpg scan_box=26,552,400,976 size=617x700
2026-12-02 09:34:18 UTC  READINGS  places=18 letters=36 seen_sha256=658351f8109e3871fb7055919c049e428aa829969aecbd115de86dcaa3c3ff43
2026-12-02 09:35:51 UTC  CROP  P21 P21_c03.jpg scan_box=806,2174,956,2254 size=700x373
2026-12-02 09:38:32 UTC  APPLY  places=18 changed=14 page_sha256=5ae9d3578d78bc1f4474e4cc8c07bb2997d1207e44aaf1d39b319bf771727a25 answers_sha256=142271b43780d77c3783af8f459a03d08a67ecea0bc67e75d7dc8b88d54a7b05 unknown_commands=0
2026-12-02 09:38:32 UTC  DONE  all conditions hold
2026-12-02 09:53:47 UTC  DONE  all conditions hold
2026-12-02 09:55:45 UTC  DONE  all conditions hold
```
