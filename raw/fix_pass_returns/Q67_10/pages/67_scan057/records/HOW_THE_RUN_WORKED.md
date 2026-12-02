# How the run worked: Q67_10_67_057

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q67_10_67_057

Page: cote 67, scan 57. Written by tools/done.py from out/progress.log, 2026-12-02 13:02:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 2 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| PLAIN | 1 |
| SKELETON | 3 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 11 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| changed, without a close-up | 1 |
| kept, on a close-up | 12 |

Changed without a close-up: P02 (none (G01 x1.00)).

## The log

```
2026-12-02 12:26:46 UTC  PLACES  places=19 pictures=6 his=0 placed_by_map=20
2026-12-02 12:28:49 UTC  CROP  P01 P01_c01.jpg scan_box=256,86,463,155 size=700x233
2026-12-02 12:28:49 UTC  CROP  P03 P03_c01.jpg scan_box=784,239,1186,312 size=700x127
2026-12-02 12:28:49 UTC  CROP  P04 P04_c01.jpg scan_box=1075,657,1411,737 size=700x167
2026-12-02 12:28:49 UTC  CROP  P05 P05_c01.jpg scan_box=259,755,446,895 size=700x524
2026-12-02 12:28:50 UTC  CROP  P06 P06_c01.jpg scan_box=824,798,1326,892 size=700x131
2026-12-02 12:28:50 UTC  CROP  P07 P07_c01.jpg scan_box=264,960,572,1062 size=700x232
2026-12-02 12:28:50 UTC  CROP  P08 P08_c01.jpg scan_box=1344,867,1633,984 size=700x283
2026-12-02 12:28:50 UTC  CROP  P09 P09_c01.jpg scan_box=561,1035,977,1136 size=700x170
2026-12-02 12:28:50 UTC  CROP  P10 P10_c01.jpg scan_box=1400,1061,1665,1127 size=700x174
2026-12-02 12:28:50 UTC  CROP  P11 P11_c01.jpg scan_box=1414,1116,1545,1157 size=700x219
2026-12-02 12:28:51 UTC  CROP  P12 P12_c01.jpg scan_box=266,1269,496,1360 size=700x277
2026-12-02 12:28:51 UTC  CROP  P13 P13_c01.jpg scan_box=1246,1227,1605,1343 size=700x226
2026-12-02 12:28:51 UTC  CROP  P14 P14_c01.jpg scan_box=341,1588,564,1724 size=700x427
2026-12-02 12:28:51 UTC  CROP  P15 P15_c01.jpg scan_box=487,1646,703,1743 size=700x314
2026-12-02 12:28:51 UTC  CROP  P16 P16_c01.jpg scan_box=1139,1718,1502,1822 size=700x201
2026-12-02 12:28:51 UTC  CROP  P17 P17_c01.jpg scan_box=409,1889,728,1995 size=700x233
2026-12-02 12:28:52 UTC  CROP  P18 P18_c01.jpg scan_box=931,1782,1235,1915 size=700x306
2026-12-02 12:28:52 UTC  CROP  P19 P19_c01.jpg scan_box=1260,1852,1511,1953 size=700x282
2026-12-02 12:28:52 UTC  CROP  P20 P20_c01.jpg scan_box=1181,1943,1534,2146 size=700x403
2026-12-02 12:29:43 UTC  CROP  P04 P04_c02.jpg scan_box=607,651,1067,745 size=700x143
2026-12-02 12:29:43 UTC  CROP  P20 P20_c02.jpg scan_box=884,2052,1190,2146 size=700x215
2026-12-02 12:29:44 UTC  CROP  P20 P20_c03.jpg scan_box=319,2158,941,2277 size=700x134
2026-12-02 12:29:45 UTC  CROP  P03 P03_c02.jpg scan_box=1148,252,1630,331 size=700x115
2026-12-02 12:30:31 UTC  READINGS  places=19 letters=38 seen_sha256=0383f233f536dd9bc0c0d348dfe479c11b5222f54c74a86a7a23e66077ad1df8
2026-12-02 12:35:27 UTC  APPLY  places=19 changed=8 page_sha256=21d37cea8d217d79a2bfe1260ce7fb472fbd40816a7540d02dd04fc7aececa0b answers_sha256=4c5c807b20b3d7cf8f4925d9d1b8c0600e2f459ef7c6be9c44a272eb4cb15b0a unknown_commands=0
2026-12-02 12:35:27 UTC  DONE  all conditions hold
2026-12-02 13:02:41 UTC  DONE  all conditions hold
```
