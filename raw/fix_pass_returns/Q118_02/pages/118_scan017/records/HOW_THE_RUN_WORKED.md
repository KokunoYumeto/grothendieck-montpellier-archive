# How the run worked: Q118_02_118_017

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q118_02_118_017

Page: cote 118, scan 17. Written by tools/done.py from out/progress.log, 2026-12-02 09:24:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 6 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 15 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| changed, without a close-up | 1 |
| kept, on a close-up | 7 |

Changed without a close-up: P01 (none (G01 x1.00)).

## The log

```
2026-12-02 09:04:02 UTC  PLACES  places=21 pictures=5 his=0 placed_by_map=23
2026-12-02 09:04:39 UTC  CROP  P02 P02_c01.jpg scan_box=518,146,945,245 size=700x162
2026-12-02 09:04:39 UTC  CROP  P03 P03_c01.jpg scan_box=301,244,496,315 size=700x255
2026-12-02 09:04:39 UTC  CROP  P04 P04_c01.jpg scan_box=411,318,672,386 size=700x182
2026-12-02 09:04:39 UTC  CROP  P05 P05_c01.jpg scan_box=749,306,946,383 size=700x274
2026-12-02 09:04:39 UTC  CROP  P06 P06_c01.jpg scan_box=438,376,686,444 size=700x192
2026-12-02 09:04:39 UTC  CROP  P07 P07_c01.jpg scan_box=750,376,945,451 size=700x269
2026-12-02 09:04:40 UTC  CROP  P08 P08_c01.jpg scan_box=580,511,1056,606 size=700x140
2026-12-02 09:04:40 UTC  CROP  P09 P09_c01.jpg scan_box=384,593,759,698 size=700x196
2026-12-02 09:04:40 UTC  CROP  P10 P10_c01.jpg scan_box=839,606,1062,689 size=700x261
2026-12-02 09:04:40 UTC  CROP  P11 P11_c01.jpg scan_box=257,689,617,784 size=700x185
2026-12-02 09:04:40 UTC  CROP  P11 P11_c02.jpg scan_box=822,686,1362,781 size=700x123
2026-12-02 09:04:40 UTC  CROP  P12 P12_c01.jpg scan_box=420,821,789,908 size=700x165
2026-12-02 09:04:41 UTC  CROP  P13 P13_c01.jpg scan_box=433,894,793,969 size=700x146
2026-12-02 09:04:41 UTC  CROP  P14 P14_c01.jpg scan_box=872,926,1522,1025 size=700x107
2026-12-02 09:04:41 UTC  CROP  P16 P16_c01.jpg scan_box=669,1576,1077,1691 size=700x197
2026-12-02 09:04:41 UTC  CROP  P17 P17_c01.jpg scan_box=1146,1686,1511,1756 size=700x134
2026-12-02 09:04:41 UTC  CROP  P18 P18_c01.jpg scan_box=375,1733,771,1888 size=700x274
2026-12-02 09:04:41 UTC  CROP  P19 P19_c01.jpg scan_box=783,1739,1254,1907 size=700x250
2026-12-02 09:04:41 UTC  CROP  P20 P20_c01.jpg scan_box=595,1900,995,2037 size=700x240
2026-12-02 09:04:42 UTC  CROP  P21 P21_c01.jpg scan_box=578,2033,939,2120 size=700x169
2026-12-02 09:04:42 UTC  CROP  P23 P23_c01.jpg scan_box=587,2105,1128,2212 size=700x138
2026-12-02 09:05:36 UTC  CROP  P23 P23_c02.jpg scan_box=1149,2059,1655,2207 size=700x205 on=page.jpg
2026-12-02 09:05:36 UTC  CROP  P16 P16_c02.jpg scan_box=672,1613,745,1682 size=700x662
2026-12-02 09:05:37 UTC  CROP  P18 P18_c02.jpg scan_box=591,1804,669,1867 size=700x565
2026-12-02 09:05:37 UTC  CROP  P20 P20_c02.jpg scan_box=713,1901,802,1974 size=700x574
2026-12-02 09:05:37 UTC  CROP  P20 P20_c03.jpg scan_box=726,1969,806,2033 size=700x560
2026-12-02 09:06:35 UTC  READINGS  places=21 letters=40 seen_sha256=aac954658dc98dc542d80d3475f74803e610d6bd8d89e94eb08536633b899652
2026-12-02 09:08:37 UTC  CROP  P08 P08_c02.jpg scan_box=1045,489,1326,591 size=700x254
2026-12-02 09:11:54 UTC  APPLY  places=21 changed=16 page_sha256=5f38b4b75431a65aa0ebd0db3caacc5f8403f52a48a0193efaf9d7072a572e46 answers_sha256=2e2a4d8d4380e812d4231e97c803692ece80dc28b3f851b567f4b75ada234fc8 unknown_commands=0
2026-12-02 09:11:54 UTC  DONE  all conditions hold
2026-12-02 09:24:56 UTC  DONE  all conditions hold
```
