# How the run worked: Q60_03_60_051

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q60_03_60_051

Page: cote 60, scan 51. Written by tools/done.py from out/progress.log, 2026-12-02 12:57:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 9 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SKELETON | 3 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 11 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:28:10 UTC  PLACES  places=15 pictures=4 his=0 placed_by_map=15
2026-12-02 12:29:03 UTC  CROP  P01 P01_c01.jpg scan_box=417,190,555,284 size=700x477
2026-12-02 12:29:03 UTC  CROP  P02 P02_c01.jpg scan_box=458,384,805,480 size=700x194
2026-12-02 12:29:03 UTC  CROP  P03 P03_c01.jpg scan_box=98,512,195,603 size=700x657
2026-12-02 12:29:04 UTC  CROP  P04 P04_c01.jpg scan_box=457,508,633,599 size=700x362
2026-12-02 12:29:04 UTC  CROP  P04 P04_c02.jpg scan_box=674,508,898,605 size=700x303
2026-12-02 12:29:04 UTC  CROP  P05 P05_c01.jpg scan_box=260,670,537,759 size=700x225
2026-12-02 12:29:04 UTC  CROP  P06 P06_c01.jpg scan_box=255,747,719,836 size=700x134
2026-12-02 12:29:04 UTC  CROP  P06 P06_c02.jpg scan_box=481,835,748,927 size=700x241
2026-12-02 12:29:05 UTC  CROP  P08 P08_c01.jpg scan_box=744,1208,980,1333 size=700x371
2026-12-02 12:29:05 UTC  CROP  P08 P08_c02.jpg scan_box=465,1378,841,1480 size=700x190
2026-12-02 12:29:05 UTC  CROP  P09 P09_c01.jpg scan_box=420,1592,591,1675 size=700x340
2026-12-02 12:29:05 UTC  CROP  P10 P10_c01.jpg scan_box=618,1591,913,1667 size=700x180
2026-12-02 12:29:05 UTC  CROP  P11 P11_c01.jpg scan_box=1304,1557,1378,1669 size=462x700
2026-12-02 12:29:06 UTC  CROP  P12 P12_c01.jpg scan_box=427,1668,605,1755 size=700x342
2026-12-02 12:29:06 UTC  CROP  P13 P13_c01.jpg scan_box=447,1810,745,1896 size=700x202
2026-12-02 12:29:06 UTC  CROP  P14 P14_c01.jpg scan_box=829,1805,1085,1870 size=700x178
2026-12-02 12:29:06 UTC  CROP  P15 P15_c01.jpg scan_box=673,1927,932,2040 size=700x305
2026-12-02 12:29:06 UTC  CROP  P15 P15_c02.jpg scan_box=975,1926,1192,2043 size=700x377
2026-12-02 12:29:06 UTC  CROP  P15 P15_c03.jpg scan_box=575,2039,1085,2119 size=700x110
2026-12-02 12:29:42 UTC  CROP  P07 P07_c01.jpg scan_box=552,984,740,1058 size=700x276
2026-12-02 12:29:43 UTC  CROP  P08 P08_c03.jpg scan_box=1310,1362,1595,1475 size=700x278
2026-12-02 12:30:30 UTC  READINGS  places=15 letters=23 seen_sha256=ae4f56efeefe59f95cad9e096cc1d3e32e72feaba8a541132509e9cbffc5c470
2026-12-02 12:31:27 UTC  CROP  P08 P08_c04.jpg scan_box=1503,1386,1611,1478 size=700x596
2026-12-02 12:32:57 UTC  APPLY  places=15 changed=13 page_sha256=ce14d02b4f1f19ea94ef42b4eb42edf7331ad1fa62ee5d968a04bc4a158d7d06 answers_sha256=b08056d87e0a1aecf373b73806dd363d1ce44ba1f37991db7c5563e15a402d83 unknown_commands=0
2026-12-02 12:32:58 UTC  DONE  all conditions hold
2026-12-02 12:57:44 UTC  DONE  all conditions hold
```
