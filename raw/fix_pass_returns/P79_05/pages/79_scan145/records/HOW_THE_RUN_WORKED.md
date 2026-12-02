# How the run worked: P79_05_79_145

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_05_79_145

Page: cote 79, scan 145. Written by tools/done.py from out/progress.log, 2026-12-02 08:37:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 4 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 4 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 13 |
| low | 5 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 12 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:05:16 UTC  PLACES  places=22 pictures=5 his=0 placed_by_map=29
2026-12-02 08:06:33 UTC  CROP  P02 P02_c01.jpg scan_box=458,130,612,207 size=700x350
2026-12-02 08:06:33 UTC  CROP  P03 P03_c01.jpg scan_box=1027,138,1119,213 size=700x571
2026-12-02 08:06:33 UTC  CROP  P04 P04_c01.jpg scan_box=639,205,889,288 size=700x232
2026-12-02 08:06:33 UTC  CROP  P05 P05_c01.jpg scan_box=574,353,753,451 size=700x383
2026-12-02 08:06:33 UTC  CROP  P05 P05_c02.jpg scan_box=746,353,1114,435 size=700x156
2026-12-02 08:06:33 UTC  CROP  P06 P06_c01.jpg scan_box=605,517,1022,608 size=700x153
2026-12-02 08:06:33 UTC  CROP  P06 P06_c02.jpg scan_box=730,597,1140,683 size=700x147
2026-12-02 08:06:34 UTC  CROP  P07 P07_c01.jpg scan_box=251,649,346,700 size=700x376
2026-12-02 08:06:34 UTC  CROP  P08 P08_c01.jpg scan_box=887,694,1059,761 size=700x273
2026-12-02 08:06:34 UTC  CROP  P10 P10_c01.jpg scan_box=331,808,535,879 size=700x244
2026-12-02 08:06:34 UTC  CROP  P11 P11_c01.jpg scan_box=909,777,984,835 size=700x541
2026-12-02 08:06:34 UTC  CROP  P13 P13_c01.jpg scan_box=591,895,719,974 size=700x432
2026-12-02 08:06:34 UTC  CROP  P16 P16_c01.jpg scan_box=585,1083,877,1178 size=700x228
2026-12-02 08:06:34 UTC  CROP  P16 P16_c02.jpg scan_box=1093,1061,1315,1171 size=700x347
2026-12-02 08:06:35 UTC  CROP  P18 P18_c01.jpg scan_box=685,1187,1390,1306 size=700x118
2026-12-02 08:06:35 UTC  CROP  P19 P19_c01.jpg scan_box=1123,1254,1283,1344 size=700x394
2026-12-02 08:06:35 UTC  CROP  P21 P21_c01.jpg scan_box=682,1662,863,1739 size=700x298
2026-12-02 08:06:35 UTC  CROP  P23 P23_c01.jpg scan_box=603,1855,772,1934 size=700x327
2026-12-02 08:06:35 UTC  CROP  P23 P23_c02.jpg scan_box=1067,1786,1256,1907 size=700x448
2026-12-02 08:06:35 UTC  CROP  P24 P24_c01.jpg scan_box=1157,1907,1327,1977 size=700x288
2026-12-02 08:06:36 UTC  CROP  P25 P25_c01.jpg scan_box=259,2035,394,2122 size=700x451
2026-12-02 08:06:36 UTC  CROP  P26 P26_c01.jpg scan_box=740,1995,1095,2089 size=700x185
2026-12-02 08:06:36 UTC  CROP  P28 P28_c01.jpg scan_box=705,2101,1379,2239 size=700x143
2026-12-02 08:06:36 UTC  CROP  P29 P29_c01.jpg scan_box=664,2221,1007,2315 size=700x192
2026-12-02 08:07:27 UTC  CROP  P05 P05_c03.jpg scan_box=1008,408,1311,503 size=700x219
2026-12-02 08:07:27 UTC  CROP  P25 P25_c02.jpg scan_box=240,2018,441,2134 size=700x404
2026-12-02 08:08:07 UTC  READINGS  places=22 letters=44 seen_sha256=b563e2391d679815d239111474e1c46c3d7e97d5e02098006b7a1bbc13b8f9a8
2026-12-02 08:09:10 UTC  CROP  P28 P28_c02.jpg scan_box=640,2136,812,2204 size=700x277
2026-12-02 08:11:00 UTC  APPLY  places=22 changed=8 page_sha256=12b5639b1e0cdb3b55bd64b1b1a51f6ef9babb03c9d8285e865ced3684401a6d answers_sha256=aa3deece915d35c24ec28e1ca98d78ea1ba40291ee4ecd8278eb7a756424722b unknown_commands=0
2026-12-02 08:11:00 UTC  DONE  all conditions hold
2026-12-02 08:32:05 UTC  APPLY  places=22 changed=8 page_sha256=12b5639b1e0cdb3b55bd64b1b1a51f6ef9babb03c9d8285e865ced3684401a6d answers_sha256=b875cd8d3eabee923c9f53eb1d932e90a1d746eed529ad2ded3173375e0b1d48 unknown_commands=0
2026-12-02 08:32:05 UTC  DONE  all conditions hold
2026-12-02 08:37:08 UTC  DONE  all conditions hold
```
