# How the run worked: Q33_01_33_018

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q33_01_33_018

Page: cote 33, scan 18. Written by tools/done.py from out/progress.log, 2026-12-02 12:05:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 1 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 10 |
| low | 3 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 8 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:27:32 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=15
2026-12-02 11:29:26 UTC  CROP  P01 P01_c01.jpg scan_box=260,83,453,163 size=700x290
2026-12-02 11:29:26 UTC  CROP  P02 P02_c01.jpg scan_box=1426,185,1606,263 size=700x303
2026-12-02 11:29:26 UTC  CROP  P03 P03_c01.jpg scan_box=693,280,879,357 size=700x290
2026-12-02 11:29:27 UTC  CROP  P04 P04_c01.jpg scan_box=567,471,868,592 size=700x281
2026-12-02 11:29:27 UTC  CROP  P06 P06_c01.jpg scan_box=1060,443,1551,532 size=700x127
2026-12-02 11:29:27 UTC  CROP  P06 P06_c02.jpg scan_box=1283,517,1648,609 size=700x176
2026-12-02 11:29:27 UTC  CROP  P07 P07_c01.jpg scan_box=750,719,842,778 size=700x449
2026-12-02 11:29:28 UTC  CROP  P08 P08_c01.jpg scan_box=535,853,789,981 size=700x353
2026-12-02 11:29:28 UTC  CROP  P09 P09_c01.jpg scan_box=617,1175,1185,1384 size=700x258 on=page.jpg
2026-12-02 11:29:28 UTC  CROP  P11 P11_c01.jpg scan_box=500,1507,570,1577 size=700x700
2026-12-02 11:29:28 UTC  CROP  P13 P13_c01.jpg scan_box=992,1573,1207,1660 size=700x283
2026-12-02 11:29:28 UTC  CROP  P15 P15_c01.jpg scan_box=804,1687,930,1798 size=700x617
2026-12-02 11:29:29 UTC  CROP  P15 P15_c02.jpg scan_box=894,1687,1093,1805 size=700x415
2026-12-02 11:30:51 UTC  READINGS  places=14 letters=28 seen_sha256=79443112b12920a142c65d9dd6b7cec442d1941145b8c5e601a97c60d1a9193e
2026-12-02 11:32:10 UTC  CROP  P06 P06_c03.jpg scan_box=1095,498,1229,582 size=700x439
2026-12-02 11:32:11 UTC  CROP  P13 P13_c02.jpg scan_box=757,1388,832,1457 size=700x644 on=G03
2026-12-02 11:32:11 UTC  CROP  X01 X01_c01.jpg scan_box=894,1368,962,1480 size=425x700 on=G03
2026-12-02 11:34:37 UTC  APPLY  places=14 changed=4 page_sha256=d0ca3ad73e74ac378c0b16e2fa972e08d3a6bd545fd7ea215a8d15903d81137b answers_sha256=cad4a12660c5c01df5981fcfed0831ef24b0a33ba588e4e15d87b72526229cd6 unknown_commands=0
2026-12-02 11:34:37 UTC  DONE  all conditions hold
2026-12-02 12:05:38 UTC  DONE  all conditions hold
```
