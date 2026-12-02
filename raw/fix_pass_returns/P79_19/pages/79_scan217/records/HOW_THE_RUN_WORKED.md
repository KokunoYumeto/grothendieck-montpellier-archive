# How the run worked: P79_19_79_217

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_19_79_217

Page: cote 79, scan 217. Written by tools/done.py from out/progress.log, 2026-12-02 08:28:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 1 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 9 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:22:45 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=15
2026-12-02 08:23:27 UTC  CROP  P01 P01_c01.jpg scan_box=511,132,918,211 size=700x136
2026-12-02 08:23:28 UTC  CROP  P02 P02_c01.jpg scan_box=549,474,918,568 size=700x178
2026-12-02 08:23:28 UTC  CROP  P02 P02_c02.jpg scan_box=917,379,1161,475 size=700x275
2026-12-02 08:23:28 UTC  CROP  P03 P03_c01.jpg scan_box=549,749,1025,883 size=700x197
2026-12-02 08:23:28 UTC  CROP  P03 P03_c02.jpg scan_box=1176,753,1570,841 size=700x156
2026-12-02 08:23:28 UTC  CROP  P04 P04_c01.jpg scan_box=858,934,1150,1023 size=700x213
2026-12-02 08:23:28 UTC  CROP  P05 P05_c01.jpg scan_box=1245,893,1488,980 size=700x251
2026-12-02 08:23:29 UTC  CROP  P07 P07_c01.jpg scan_box=298,1118,948,1335 size=700x234
2026-12-02 08:23:29 UTC  CROP  P08 P08_c01.jpg scan_box=732,1310,1070,1474 size=700x340
2026-12-02 08:23:29 UTC  CROP  P08 P08_c02.jpg scan_box=1104,1266,1406,1379 size=700x262
2026-12-02 08:23:29 UTC  CROP  P09 P09_c01.jpg scan_box=932,1574,1012,1655 size=691x700
2026-12-02 08:23:29 UTC  CROP  P10 P10_c01.jpg scan_box=756,1671,878,1812 size=606x700
2026-12-02 08:23:29 UTC  CROP  P11 P11_c01.jpg scan_box=838,1646,1064,1742 size=700x297
2026-12-02 08:23:29 UTC  CROP  P12 P12_c01.jpg scan_box=946,1699,1234,1819 size=700x292
2026-12-02 08:23:30 UTC  CROP  P14 P14_c01.jpg scan_box=595,2061,1048,2190 size=700x199
2026-12-02 08:23:30 UTC  CROP  P15 P15_c01.jpg scan_box=838,2231,1103,2329 size=700x259
2026-12-02 08:23:30 UTC  CROP  P15 P15_c02.jpg scan_box=1189,2165,1574,2309 size=700x262
2026-12-02 08:24:07 UTC  CROP  P01 P01_c02.jpg scan_box=835,114,935,207 size=700x651
2026-12-02 08:24:07 UTC  CROP  P08 P08_c03.jpg scan_box=635,1304,738,1416 size=644x700
2026-12-02 08:24:07 UTC  CROP  P02 P02_c03.jpg scan_box=748,479,1002,572 size=700x256
2026-12-02 08:24:58 UTC  READINGS  places=13 letters=25 seen_sha256=43edb42be6025abda6928e05103ab13e2cc7097ba79207257fa05c9ed85f0654
2026-12-02 08:26:49 UTC  APPLY  places=13 changed=1 page_sha256=6eed13fe6616b4df00a3e82fd2ebde349345cbd847bbf0f29e5bd2b7e0a17782 answers_sha256=7885898cd6cd5f818ca71809d1b009c1631ff19ffde4b338f1f8b5821d0941c3 unknown_commands=0
2026-12-02 08:26:49 UTC  DONE  all conditions hold
2026-12-02 08:28:40 UTC  DONE  all conditions hold
```
