# How the run worked: Q7_51_7_055

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q7_51_7_055

Page: cote 7, scan 55. Written by tools/done.py from out/progress.log, 2026-12-02 13:28:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 8 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 8 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:01:28 UTC  PLACES  places=15 pictures=4 his=0 placed_by_map=15
2026-12-02 13:03:54 UTC  CROP  P01 P01_c01.jpg scan_box=744,122,992,185 size=700x178
2026-12-02 13:03:55 UTC  CROP  P03 P03_c01.jpg scan_box=1356,118,1639,217 size=700x245
2026-12-02 13:03:55 UTC  CROP  P04 P04_c01.jpg scan_box=738,195,960,263 size=700x214
2026-12-02 13:03:55 UTC  CROP  P05 P05_c01.jpg scan_box=1064,326,1231,414 size=700x369
2026-12-02 13:03:56 UTC  CROP  P06 P06_c01.jpg scan_box=282,426,826,548 size=700x157
2026-12-02 13:03:56 UTC  CROP  P06 P06_c02.jpg scan_box=963,454,1613,535 size=700x87
2026-12-02 13:03:57 UTC  CROP  P07 P07_c01.jpg scan_box=676,524,827,589 size=700x301
2026-12-02 13:03:57 UTC  CROP  P08 P08_c01.jpg scan_box=626,588,835,658 size=700x234
2026-12-02 13:03:57 UTC  CROP  P09 P09_c01.jpg scan_box=1421,636,1580,728 size=700x405
2026-12-02 13:03:58 UTC  CROP  P10 P10_c01.jpg scan_box=344,1267,432,1352 size=700x676
2026-12-02 13:03:58 UTC  CROP  P10 P10_c02.jpg scan_box=1086,1144,1621,1275 size=700x171
2026-12-02 13:03:58 UTC  CROP  P11 P11_c01.jpg scan_box=1033,1490,1135,1559 size=700x474
2026-12-02 13:03:59 UTC  CROP  P12 P12_c01.jpg scan_box=1324,1545,1492,1623 size=700x325
2026-12-02 13:03:59 UTC  CROP  P13 P13_c01.jpg scan_box=605,1895,957,2009 size=700x227
2026-12-02 13:04:00 UTC  CROP  P13 P13_c02.jpg scan_box=961,1868,1420,1957 size=700x136
2026-12-02 13:04:00 UTC  CROP  P14 P14_c01.jpg scan_box=343,1997,703,2070 size=700x142
2026-12-02 13:04:00 UTC  CROP  P15 P15_c01.jpg scan_box=641,2001,987,2130 size=700x261
2026-12-02 13:04:01 UTC  CROP  P15 P15_c02.jpg scan_box=979,1952,1283,2118 size=700x382
2026-12-02 13:04:01 UTC  CROP  P15 P15_c03.jpg scan_box=1274,1944,1655,2110 size=700x305
2026-12-02 13:05:35 UTC  CROP  P13 P13_c03.jpg scan_box=621,1948,755,2009 size=700x319
2026-12-02 13:06:39 UTC  READINGS  places=15 letters=30 seen_sha256=ab87a296c4cb275217ef1145b7eacfb77b5f4810f830d176bdaf9ca5df45735b
2026-12-02 13:10:22 UTC  APPLY  places=15 changed=6 page_sha256=a5c52eb2c0808b4593eebc723672fa37bf1b21f79f37241d24aa1221b578c8fe answers_sha256=30ba9ab0dbf66a7c0d529f185c2e972150db50edfb038242b39dc3fff47275ed unknown_commands=0
2026-12-02 13:10:22 UTC  DONE  all conditions hold
2026-12-02 13:17:30 UTC  APPLY  places=15 changed=6 page_sha256=59f140aef8ed9f0223873b2a163caa6c1d4654e59ca3c274288c92c27a8705fb answers_sha256=34a8f7d106963dab8d8168a4188882d647287b71b27fd83dcc6847feb93bc7af unknown_commands=0
2026-12-02 13:17:30 UTC  DONE  all conditions hold
2026-12-02 13:28:35 UTC  DONE  all conditions hold
```
