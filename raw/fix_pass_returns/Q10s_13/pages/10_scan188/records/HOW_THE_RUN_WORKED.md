# How the run worked: Q10s_13_10_188

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q10s_13_10_188

Page: cote 10, scan 188. Written by tools/done.py from out/progress.log, 2026-12-02 16:03:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 5 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 14 |
| low | 1 |
| medium | 8 |

Flags (out/flags.tsv): 5.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 13 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:49:56 UTC  PLACES  places=23 pictures=3 his=0 placed_by_map=27
2026-12-02 15:50:53 UTC  CROP  P02 P02_c01.jpg scan_box=1237,87,1517,185 size=700x245
2026-12-02 15:50:54 UTC  CROP  P03 P03_c01.jpg scan_box=293,176,468,239 size=700x252
2026-12-02 15:50:54 UTC  CROP  P04 P04_c01.jpg scan_box=1342,184,1641,268 size=700x197
2026-12-02 15:50:54 UTC  CROP  P07 P07_c01.jpg scan_box=1382,382,1580,510 size=700x453
2026-12-02 15:50:54 UTC  CROP  P08 P08_c01.jpg scan_box=602,485,860,577 size=700x250
2026-12-02 15:50:54 UTC  CROP  P09 P09_c01.jpg scan_box=1110,496,1254,615 size=700x578
2026-12-02 15:50:55 UTC  CROP  P10 P10_c01.jpg scan_box=409,612,892,702 size=700x130
2026-12-02 15:50:55 UTC  CROP  P10 P10_c02.jpg scan_box=866,611,1179,730 size=700x266
2026-12-02 15:50:55 UTC  CROP  P11 P11_c01.jpg scan_box=665,856,731,947 size=508x700
2026-12-02 15:50:55 UTC  CROP  P12 P12_c01.jpg scan_box=972,869,1398,965 size=700x158
2026-12-02 15:50:56 UTC  CROP  P13 P13_c01.jpg scan_box=1404,884,1673,976 size=700x239
2026-12-02 15:50:56 UTC  CROP  P14 P14_c01.jpg scan_box=498,974,592,1047 size=700x544
2026-12-02 15:50:56 UTC  CROP  P15 P15_c01.jpg scan_box=547,1074,914,1268 size=700x370
2026-12-02 15:50:56 UTC  CROP  P15 P15_c02.jpg scan_box=947,1074,1511,1238 size=700x204
2026-12-02 15:50:56 UTC  CROP  P19 P19_c01.jpg scan_box=1259,1518,1439,1620 size=700x397
2026-12-02 15:50:56 UTC  CROP  P20 P20_c01.jpg scan_box=1298,1623,1566,1730 size=700x279
2026-12-02 15:50:57 UTC  CROP  P21 P21_c01.jpg scan_box=550,1724,962,1808 size=700x143
2026-12-02 15:50:57 UTC  CROP  P22 P22_c01.jpg scan_box=1217,1738,1629,1832 size=700x160
2026-12-02 15:50:57 UTC  CROP  P23 P23_c01.jpg scan_box=613,1835,983,1935 size=700x189
2026-12-02 15:50:57 UTC  CROP  P24 P24_c01.jpg scan_box=1014,1842,1136,1946 size=700x597
2026-12-02 15:50:57 UTC  CROP  P25 P25_c01.jpg scan_box=915,1965,1226,2059 size=700x212
2026-12-02 15:50:57 UTC  CROP  P26 P26_c01.jpg scan_box=441,2054,601,2129 size=700x328
2026-12-02 15:50:58 UTC  CROP  P27 P27_c01.jpg scan_box=952,2050,1082,2123 size=700x393
2026-12-02 15:50:58 UTC  CROP  P28 P28_c01.jpg scan_box=15,1803,195,2125 size=391x700
2026-12-02 15:52:34 UTC  READINGS  places=23 letters=41 seen_sha256=e4f75ca1de0372be33520deefdf8b901709791573db76ba8ec6cca11aa963cff
2026-12-02 15:52:53 UTC  CROP  P08 P08_c02.jpg scan_box=770,494,855,565 size=700x585
2026-12-02 15:54:37 UTC  APPLY  places=23 changed=9 page_sha256=89cf237507dd05472b2c27a4f6f2d0d51837020d376ac81c16ba953cc18e2e01 answers_sha256=1ba244b3e9dd3182cbeedfe7a9d07b0296ce8d9f98f77f5ae91c65c16fbb2bbf unknown_commands=0
2026-12-02 15:54:37 UTC  DONE  all conditions hold
2026-12-02 16:03:41 UTC  DONE  all conditions hold
```
