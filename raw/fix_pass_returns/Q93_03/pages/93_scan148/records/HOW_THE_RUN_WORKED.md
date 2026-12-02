# How the run worked: Q93_03_93_148

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_03_93_148

Page: cote 93, scan 148. Written by tools/done.py from out/progress.log, 2026-12-02 12:57:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SKELETON | 4 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 14 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 14 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:15:34 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=21
2026-12-02 12:17:07 UTC  CROP  P01 P01_c01.jpg scan_box=929,127,1338,212 size=700x145
2026-12-02 12:17:07 UTC  CROP  P03 P03_c01.jpg scan_box=374,332,740,434 size=700x195
2026-12-02 12:17:08 UTC  CROP  P05 P05_c01.jpg scan_box=190,428,733,512 size=700x108
2026-12-02 12:17:08 UTC  CROP  P06 P06_c01.jpg scan_box=323,500,463,569 size=700x345
2026-12-02 12:17:08 UTC  CROP  P07 P07_c01.jpg scan_box=732,553,921,626 size=700x270
2026-12-02 12:17:08 UTC  CROP  P09 P09_c01.jpg scan_box=1154,700,1655,818 size=700x165
2026-12-02 12:17:08 UTC  CROP  P10 P10_c01.jpg scan_box=793,834,1007,914 size=700x262
2026-12-02 12:17:09 UTC  CROP  P11 P11_c01.jpg scan_box=1016,832,1160,898 size=700x321
2026-12-02 12:17:09 UTC  CROP  P13 P13_c01.jpg scan_box=1053,1152,1357,1253 size=700x233
2026-12-02 12:17:09 UTC  CROP  P14 P14_c01.jpg scan_box=1347,1188,1579,1275 size=700x262
2026-12-02 12:17:09 UTC  CROP  P16 P16_c01.jpg scan_box=562,1363,702,1487 size=700x620
2026-12-02 12:17:09 UTC  CROP  P16 P16_c02.jpg scan_box=820,1353,977,1457 size=700x464
2026-12-02 12:17:09 UTC  CROP  P17 P17_c01.jpg scan_box=594,1499,1449,1588 size=700x73 on=G05
2026-12-02 12:17:10 UTC  CROP  P18 P18_c01.jpg scan_box=892,1550,1349,1639 size=700x136 on=G05
2026-12-02 12:17:10 UTC  CROP  P19 P19_c01.jpg scan_box=642,1687,741,1772 size=700x601 on=G05
2026-12-02 12:17:10 UTC  CROP  P19 P19_c02.jpg scan_box=961,1670,1182,1760 size=700x285 on=G05
2026-12-02 12:17:10 UTC  CROP  P20 P20_c01.jpg scan_box=681,1852,816,1934 size=700x425
2026-12-02 12:17:10 UTC  CROP  P20 P20_c02.jpg scan_box=994,1790,1261,1888 size=700x257
2026-12-02 12:17:11 UTC  CROP  P21 P21_c01.jpg scan_box=594,1891,801,1982 size=700x308
2026-12-02 12:17:11 UTC  CROP  P21 P21_c02.jpg scan_box=1196,1856,1630,1942 size=700x139
2026-12-02 12:17:11 UTC  CROP  P22 P22_c01.jpg scan_box=11,1638,267,1866 size=700x623 on=page.jpg
2026-12-02 12:17:11 UTC  CROP  P23 P23_c01.jpg scan_box=16,1887,247,2024 size=700x415 on=G05
2026-12-02 12:17:11 UTC  CROP  P24 P24_c01.jpg scan_box=38,2025,602,2117 size=700x114 on=page.jpg
2026-12-02 12:18:38 UTC  READINGS  places=18 letters=36 seen_sha256=f412fac737afbeca80e8f6a5deccfbe864fbbf84d5aeb92a3519590c0ed01425
2026-12-02 12:26:23 UTC  CROP  P18 P18_c02.jpg scan_box=1003,1540,1165,1629 size=700x385 on=G05
2026-12-02 12:26:23 UTC  CROP  P21 P21_c03.jpg scan_box=594,1953,882,2059 size=700x258 on=G05
2026-12-02 12:26:23 UTC  CROP  X01 X01_c01.jpg scan_box=1193,1588,1655,1680 size=700x139 on=G05
2026-12-02 12:28:12 UTC  APPLY  places=18 changed=4 page_sha256=71a7447012650cd40be3f183d9170b3e3cccf546f56065a64a76895d3a709057 answers_sha256=e8f22e2514ade7bcca423f21877f75378a03a40d2515b09c2eceeff537a53d0b unknown_commands=0
2026-12-02 12:28:12 UTC  DONE  all conditions hold
2026-12-02 12:57:54 UTC  DONE  all conditions hold
```
