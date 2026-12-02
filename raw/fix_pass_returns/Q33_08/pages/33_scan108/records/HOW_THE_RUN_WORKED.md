# How the run worked: Q33_08_33_108

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q33_08_33_108

Page: cote 33, scan 108. Written by tools/done.py from out/progress.log, 2026-12-02 12:13:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 6 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:53:34 UTC  PLACES  places=13 pictures=7 his=0 placed_by_map=17
2026-12-02 11:53:53 UTC  CROP  P02 P02_c01.jpg scan_box=1158,433,1467,507 size=700x168
2026-12-02 11:53:53 UTC  CROP  P03 P03_c01.jpg scan_box=630,678,1165,779 size=700x132
2026-12-02 11:53:53 UTC  CROP  P04 P04_c01.jpg scan_box=866,738,1298,804 size=700x107
2026-12-02 11:53:53 UTC  CROP  P05 P05_c01.jpg scan_box=1442,693,1582,813 size=700x600
2026-12-02 11:53:53 UTC  CROP  P06 P06_c01.jpg scan_box=1544,731,1699,826 size=700x429
2026-12-02 11:53:54 UTC  CROP  P08 P08_c01.jpg scan_box=1351,829,1596,916 size=700x249
2026-12-02 11:53:54 UTC  CROP  P09 P09_c01.jpg scan_box=466,1121,967,1210 size=700x124
2026-12-02 11:53:54 UTC  CROP  P10 P10_c01.jpg scan_box=332,1205,598,1292 size=700x229
2026-12-02 11:53:54 UTC  CROP  P11 P11_c01.jpg scan_box=207,1346,518,1552 size=700x464
2026-12-02 11:53:54 UTC  CROP  P12 P12_c01.jpg scan_box=1004,1554,1286,1622 size=700x169
2026-12-02 11:53:55 UTC  CROP  P13 P13_c01.jpg scan_box=1146,1706,1304,1798 size=700x408
2026-12-02 11:53:55 UTC  CROP  P15 P15_c01.jpg scan_box=659,1920,791,1996 size=700x403
2026-12-02 11:53:55 UTC  CROP  P16 P16_c01.jpg scan_box=1012,1916,1121,2001 size=700x546
2026-12-02 11:56:03 UTC  READINGS  places=13 letters=25 seen_sha256=fb7d7473e87204863d34cff8669e6400e5308415f5310cf08ca93b9dee69c722
2026-12-02 11:57:15 UTC  CROP  P03 P03_c02.jpg scan_box=631,696,888,741 size=700x123
2026-12-02 11:57:15 UTC  CROP  P09 P09_c02.jpg scan_box=476,1124,669,1209 size=700x308
2026-12-02 11:57:16 UTC  CROP  P09 P09_c03.jpg scan_box=676,1125,962,1211 size=700x210
2026-12-02 11:59:33 UTC  APPLY  places=13 changed=7 page_sha256=3edcef53ffd1aac3de52a590384debb4f97b86f9f30d7e3af539b70007afb222 answers_sha256=08b4a5a7f0a23f4108864896ae94d9bd1e01e1b5efd23bfe8a48f3293285161e unknown_commands=0
2026-12-02 11:59:33 UTC  DONE  all conditions hold
2026-12-02 12:13:48 UTC  DONE  all conditions hold
```
