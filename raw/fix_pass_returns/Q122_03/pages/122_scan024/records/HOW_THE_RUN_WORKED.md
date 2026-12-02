# How the run worked: Q122_03_122_024

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q122_03_122_024

Page: cote 122, scan 24. Written by tools/done.py from out/progress.log, 2026-12-02 12:25:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 3 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 8 |
| low | 2 |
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
2026-12-02 11:33:23 UTC  PLACES  places=14 pictures=6 his=0 placed_by_map=11
2026-12-02 11:35:27 UTC  CROP  P01 P01_c01.jpg scan_box=1197,15,1524,69 size=700x116
2026-12-02 11:35:28 UTC  CROP  P02 P02_c01.jpg scan_box=633,310,740,369 size=700x386
2026-12-02 11:35:28 UTC  CROP  P02 P02_c02.jpg scan_box=869,302,985,372 size=700x422
2026-12-02 11:35:28 UTC  CROP  P02 P02_c03.jpg scan_box=635,361,778,440 size=700x387
2026-12-02 11:35:28 UTC  CROP  P04 P04_c01.jpg scan_box=169,625,283,763 size=578x700 on=page.jpg
2026-12-02 11:35:28 UTC  CROP  P05 P05_c01.jpg scan_box=876,591,1096,692 size=700x321
2026-12-02 11:35:28 UTC  CROP  P05 P05_c02.jpg scan_box=1215,621,1393,687 size=700x260
2026-12-02 11:35:29 UTC  CROP  P06 P06_c01.jpg scan_box=880,1088,1558,1173 size=700x88
2026-12-02 11:35:29 UTC  CROP  P07 P07_c01.jpg scan_box=518,1164,913,1245 size=700x144
2026-12-02 11:35:29 UTC  CROP  P08 P08_c01.jpg scan_box=924,1307,1241,1377 size=700x155
2026-12-02 11:35:29 UTC  CROP  P09 P09_c01.jpg scan_box=872,1392,1216,1469 size=700x157
2026-12-02 11:35:29 UTC  CROP  P10 P10_c01.jpg scan_box=998,1653,1361,1822 size=700x326
2026-12-02 11:35:29 UTC  CROP  P11 P11_c01.jpg scan_box=696,1885,803,2011 size=594x700
2026-12-02 11:35:30 UTC  CROP  P11 P11_c02.jpg scan_box=881,1875,998,2008 size=616x700
2026-12-02 11:35:30 UTC  CROP  P12 P12_c01.jpg scan_box=578,2067,723,2182 size=700x555
2026-12-02 11:35:30 UTC  CROP  P12 P12_c02.jpg scan_box=1495,2020,1595,2158 size=507x700
2026-12-02 11:35:30 UTC  CROP  P15 P15_c01.jpg scan_box=64,680,136,804 size=406x700
2026-12-02 11:35:30 UTC  CROP  P16 P16_c01.jpg scan_box=47,759,507,1227 size=688x700 on=page.jpg
2026-12-02 11:36:27 UTC  CROP  P11 P11_c03.jpg scan_box=956,1957,1041,2015 size=700x478
2026-12-02 11:36:27 UTC  CROP  P05 P05_c03.jpg scan_box=662,692,801,734 size=700x212
2026-12-02 11:36:27 UTC  CROP  P17 P17_c01.jpg scan_box=837,1077,936,1207 size=533x700 on=page.jpg
2026-12-02 11:37:43 UTC  READINGS  places=14 letters=27 seen_sha256=063d90248cc094e741b3a6412f3cb7c7938a51eaa738fcd9c4fc630a755c69d9
2026-12-02 11:41:39 UTC  APPLY  places=14 changed=7 page_sha256=4f536700e4a10e6d604806c7bce7e6b256d1bdb5204dfb505fe461334b14aace answers_sha256=c04e97672dc999b74bde1075198eeafa00a7a1668c59ec109b6364b4a574c38d unknown_commands=0
2026-12-02 11:41:39 UTC  DONE  all conditions hold
2026-12-02 12:17:21 UTC  DONE  all conditions hold
2026-12-02 12:24:23 UTC  APPLY  places=14 changed=7 page_sha256=4f536700e4a10e6d604806c7bce7e6b256d1bdb5204dfb505fe461334b14aace answers_sha256=1d8fb2c1e38f80202b9c53c8bdb42b9e2706627395cd406a6ba1ddaaa4a9dce3 unknown_commands=0
2026-12-02 12:24:24 UTC  DONE  all conditions hold
2026-12-02 12:25:24 UTC  DONE  all conditions hold
```
