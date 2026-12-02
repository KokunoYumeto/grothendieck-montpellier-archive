# How the run worked: Q62_13_62_025

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q62_13_62_025

Page: cote 62, scan 25. Written by tools/done.py from out/progress.log, 2026-12-02 13:11:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| PLAIN | 5 |
| SENSE | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 8 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:30:41 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=15
2026-12-02 12:31:44 UTC  CROP  P02 P02_c01.jpg scan_box=247,219,750,327 size=700x150
2026-12-02 12:31:44 UTC  CROP  P03 P03_c01.jpg scan_box=928,226,1458,386 size=700x211
2026-12-02 12:31:44 UTC  CROP  P04 P04_c01.jpg scan_box=450,369,867,610 size=700x405 on=page.jpg
2026-12-02 12:31:44 UTC  CROP  P05 P05_c01.jpg scan_box=1092,503,1417,641 size=700x297 on=page.jpg
2026-12-02 12:31:44 UTC  CROP  P06 P06_c01.jpg scan_box=439,701,760,827 size=700x275 on=page.jpg
2026-12-02 12:31:44 UTC  CROP  P06 P06_c02.jpg scan_box=706,697,1069,789 size=700x177 on=page.jpg
2026-12-02 12:31:45 UTC  CROP  P07 P07_c01.jpg scan_box=744,796,1134,965 size=700x303 on=page.jpg
2026-12-02 12:31:45 UTC  CROP  P07 P07_c02.jpg scan_box=1111,796,1516,961 size=700x285 on=page.jpg
2026-12-02 12:31:45 UTC  CROP  P08 P08_c01.jpg scan_box=509,1117,620,1222 size=700x662 on=G02
2026-12-02 12:31:45 UTC  CROP  P11 P11_c01.jpg scan_box=891,1388,1280,1480 size=700x166 on=G02
2026-12-02 12:31:45 UTC  CROP  P12 P12_c01.jpg scan_box=604,1515,985,1689 size=700x320
2026-12-02 12:31:46 UTC  CROP  P12 P12_c02.jpg scan_box=996,1537,1264,1658 size=700x316
2026-12-02 12:31:46 UTC  CROP  P13 P13_c01.jpg scan_box=781,1731,1059,1852 size=700x305
2026-12-02 12:31:46 UTC  CROP  P14 P14_c01.jpg scan_box=800,1848,1066,1969 size=700x318
2026-12-02 12:31:46 UTC  CROP  P15 P15_c01.jpg scan_box=640,1971,1108,2102 size=700x196
2026-12-02 12:31:46 UTC  CROP  P16 P16_c01.jpg scan_box=1294,1567,1665,1905 size=700x638 on=G03
2026-12-02 12:32:57 UTC  CROP  P08 P08_c02.jpg scan_box=375,986,916,1125 size=700x180 on=G02
2026-12-02 12:32:57 UTC  CROP  P16 P16_c02.jpg scan_box=1562,1706,1605,1755 size=614x700 on=G03
2026-12-02 12:32:57 UTC  CROP  X01 X01_c01.jpg scan_box=1079,85,1197,166 size=700x481 on=G01
2026-12-02 12:33:59 UTC  READINGS  places=13 letters=24 seen_sha256=45cbb039ac347216140025647eae00b596cf2f06c16f96d0e722ef9bc87026bd
2026-12-02 12:36:00 UTC  APPLY  places=13 changed=5 page_sha256=8e088be1deedfa70b8e2715db7ea6ad2b6bff2cabac2475a90a4b9218e3efe08 answers_sha256=e50bd5ea62fcac8cab2f2a4050e13ff1485b3328f6b3e5f86e6ff0cc9b3d73c9 unknown_commands=0
2026-12-02 12:36:01 UTC  DONE  all conditions hold
2026-12-02 13:11:24 UTC  DONE  all conditions hold
```
