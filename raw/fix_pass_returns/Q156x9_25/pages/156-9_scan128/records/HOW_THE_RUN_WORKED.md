# How the run worked: Q156x9_25_156-9_128

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_25_156-9_128

Page: cote 156-9, scan 128. Written by tools/done.py from out/progress.log, 2026-12-03 14:35:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 6 |
| open | 1 |

| decided by | places |
|---|---|
| PAGE | 6 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 10 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:29:57 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=15
2026-12-03 14:31:36 UTC  CROP  P01 P01_c01.jpg scan_box=623,108,758,190 size=700x425
2026-12-03 14:31:36 UTC  CROP  P02 P02_c01.jpg scan_box=625,202,875,285 size=700x232
2026-12-03 14:31:36 UTC  CROP  P03 P03_c01.jpg scan_box=904,191,1438,295 size=700x136
2026-12-03 14:31:37 UTC  CROP  P05 P05_c01.jpg scan_box=778,397,1223,509 size=700x176
2026-12-03 14:31:37 UTC  CROP  P06 P06_c01.jpg scan_box=277,528,660,650 size=700x223
2026-12-03 14:31:37 UTC  CROP  P08 P08_c01.jpg scan_box=539,988,941,1097 size=700x190
2026-12-03 14:31:37 UTC  CROP  P09 P09_c01.jpg scan_box=957,1055,1170,1141 size=700x283
2026-12-03 14:31:37 UTC  CROP  P10 P10_c01.jpg scan_box=474,1541,879,1659 size=700x204
2026-12-03 14:31:37 UTC  CROP  P12 P12_c01.jpg scan_box=717,1825,959,1876 size=700x148
2026-12-03 14:31:38 UTC  CROP  P13 P13_c01.jpg scan_box=868,1865,947,1932 size=700x594
2026-12-03 14:31:38 UTC  CROP  P14 P14_c01.jpg scan_box=295,1981,427,2261 size=330x700 on=page.jpg
2026-12-03 14:31:38 UTC  CROP  P15 P15_c01.jpg scan_box=392,2063,633,2142 size=700x229
2026-12-03 14:31:38 UTC  CROP  P16 P16_c01.jpg scan_box=403,2153,716,2237 size=700x188
2026-12-03 14:31:38 UTC  CROP  P18 P18_c01.jpg scan_box=3,1889,443,2105 size=700x344 on=page.jpg
2026-12-03 14:31:38 UTC  CROP  P18 P18_c02.jpg scan_box=267,1909,707,2041 size=700x210 on=page.jpg
2026-12-03 14:31:39 UTC  CROP  P18 P18_c03.jpg scan_box=18,2060,359,2268 size=700x427
2026-12-03 14:33:02 UTC  READINGS  places=14 letters=25 seen_sha256=b43f274dd92c5b3e4c80c12f1e1714e8486fe450f9de35ed60ac43cb1322b7fa
2026-12-03 14:35:17 UTC  APPLY  places=14 changed=7 page_sha256=58fd39670294bd2adc8829aa6ce33b9b2006d933d3d8f7d2d1305607065bf004 answers_sha256=aafaac271e3802880420aa1580df6317bb159697b012f73078553b7172698188 unknown_commands=0
2026-12-03 14:35:17 UTC  DONE  all conditions hold
```
