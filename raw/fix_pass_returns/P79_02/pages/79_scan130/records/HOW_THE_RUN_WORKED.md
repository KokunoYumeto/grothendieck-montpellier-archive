# How the run worked: P79_02_79_130

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_02_79_130

Page: cote 79, scan 130. Written by tools/done.py from out/progress.log, 2026-12-02 08:24:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 7 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 12 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 7 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-01 18:42:19 UTC  PLACES  places=17 pictures=4 his=0 placed_by_map=23
2026-12-01 18:43:03 UTC  CROP  P01 P01_c01.jpg scan_box=739,236,1024,333 size=700x238
2026-12-01 18:43:06 UTC  CROP  P03 P03_c01.jpg scan_box=602,374,1018,503 size=700x217
2026-12-01 18:43:07 UTC  CROP  P05 P05_c01.jpg scan_box=625,516,875,651 size=700x378
2026-12-01 18:43:08 UTC  CROP  P08 P08_c01.jpg scan_box=1208,891,1323,981 size=700x548
2026-12-01 18:43:09 UTC  CROP  P09 P09_c01.jpg scan_box=1467,849,1663,942 size=700x332
2026-12-01 18:43:10 UTC  CROP  P11 P11_c01.jpg scan_box=1027,1145,1324,1227 size=700x193
2026-12-01 18:43:11 UTC  CROP  P13 P13_c01.jpg scan_box=472,1378,644,1476 size=700x399
2026-12-01 18:43:12 UTC  CROP  P15 P15_c01.jpg scan_box=734,1504,978,1596 size=700x264
2026-12-01 18:43:13 UTC  CROP  P16 P16_c01.jpg scan_box=1282,1484,1506,1583 size=700x309
2026-12-01 18:43:15 UTC  CROP  P17 P17_c01.jpg scan_box=297,1734,431,1832 size=700x512
2026-12-01 18:43:15 UTC  CROP  P18 P18_c01.jpg scan_box=565,1724,871,1810 size=700x197
2026-12-01 18:43:16 UTC  CROP  P21 P21_c01.jpg scan_box=1429,1774,1546,1839 size=700x389
2026-12-01 18:43:16 UTC  CROP  P22 P22_c01.jpg scan_box=495,1900,864,2007 size=700x203
2026-12-01 18:43:16 UTC  CROP  P22 P22_c02.jpg scan_box=858,1885,1197,2027 size=700x293
2026-12-01 18:43:17 UTC  CROP  P22 P22_c03.jpg scan_box=1197,1878,1665,2000 size=700x182
2026-12-01 18:43:17 UTC  CROP  P23 P23_c01.jpg scan_box=1342,1981,1549,2094 size=700x382
2026-12-02 07:57:37 UTC  CROP  P04 P04_c01.jpg scan_box=267,486,561,576 size=700x214
2026-12-02 07:57:37 UTC  CROP  P20 P20_c01.jpg scan_box=787,1780,861,1853 size=700x691
2026-12-02 07:57:37 UTC  CROP  P21 P21_c02.jpg scan_box=838,1062,943,1137 size=700x500 on=G02
2026-12-02 07:57:38 UTC  CROP  P19 P19_c01.jpg scan_box=298,1808,513,1888 size=700x260
2026-12-02 07:58:32 UTC  READINGS  places=17 letters=33 seen_sha256=0e14edc6a5cc5662afcc5f2a382f206a9abe307d037e84f3f92cd345a1e2d94e
2026-12-02 07:59:42 UTC  CROP  P22 P22_c04.jpg scan_box=745,1890,827,1983 size=617x700
2026-12-02 08:01:18 UTC  APPLY  places=17 changed=8 page_sha256=d637870ac2683f1d8ec8d419233ab9bcfec5e4dc70efd0107dcb7c9ee1c26e2a answers_sha256=f22539ce59ceb9ea8f6ab356127391c8827a893fc50602016f53502360ed85b8 unknown_commands=0
2026-12-02 08:01:18 UTC  DONE  all conditions hold
2026-12-02 08:24:48 UTC  DONE  all conditions hold
```
