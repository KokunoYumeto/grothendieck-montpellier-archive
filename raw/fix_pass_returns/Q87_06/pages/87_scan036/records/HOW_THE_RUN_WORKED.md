# How the run worked: Q87_06_87_036

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q87_06_87_036

Page: cote 87, scan 36. Written by tools/done.py from out/progress.log, 2026-12-02 09:48:37 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 4 |
| PLAIN | 1 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 14 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 13 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:38:17 UTC  PLACES  places=19 pictures=3 his=0 placed_by_map=31
2026-12-02 09:40:10 UTC  CROP  P01 P01_c01.jpg scan_box=244,60,345,117 size=700x395
2026-12-02 09:40:10 UTC  CROP  P02 P02_c01.jpg scan_box=193,127,260,188 size=700x637
2026-12-02 09:40:10 UTC  CROP  P04 P04_c01.jpg scan_box=867,120,939,179 size=700x574
2026-12-02 09:40:11 UTC  CROP  P05 P05_c01.jpg scan_box=563,211,651,289 size=700x620
2026-12-02 09:40:11 UTC  CROP  P08 P08_c01.jpg scan_box=645,300,747,365 size=700x446
2026-12-02 09:40:11 UTC  CROP  P10 P10_c01.jpg scan_box=938,349,1109,428 size=700x323
2026-12-02 09:40:11 UTC  CROP  P11 P11_c01.jpg scan_box=1319,340,1563,426 size=700x247
2026-12-02 09:40:12 UTC  CROP  P12 P12_c01.jpg scan_box=1069,391,1163,482 size=700x678
2026-12-02 09:40:12 UTC  CROP  P13 P13_c01.jpg scan_box=214,490,348,580 size=700x470
2026-12-02 09:40:12 UTC  CROP  P17 P17_c01.jpg scan_box=1138,660,1226,752 size=670x700
2026-12-02 09:40:12 UTC  CROP  P20 P20_c01.jpg scan_box=270,856,519,969 size=700x318
2026-12-02 09:40:12 UTC  CROP  P23 P23_c01.jpg scan_box=262,1059,392,1154 size=700x512
2026-12-02 09:40:13 UTC  CROP  P24 P24_c01.jpg scan_box=1003,983,1096,1075 size=700x692
2026-12-02 09:40:13 UTC  CROP  P26 P26_c01.jpg scan_box=266,1239,402,1352 size=700x582
2026-12-02 09:40:13 UTC  CROP  P27 P27_c01.jpg scan_box=398,1405,492,1496 size=700x678
2026-12-02 09:40:13 UTC  CROP  P28 P28_c01.jpg scan_box=733,1378,930,1462 size=700x298
2026-12-02 09:40:13 UTC  CROP  P29 P29_c01.jpg scan_box=1057,1318,1355,1417 size=700x233
2026-12-02 09:40:14 UTC  CROP  P30 P30_c01.jpg scan_box=1248,1342,1418,1439 size=700x399
2026-12-02 09:40:14 UTC  CROP  P31 P31_c01.jpg scan_box=1109,1437,1304,1518 size=700x291
2026-12-02 09:40:53 UTC  CROP  P12 P12_c02.jpg scan_box=835,405,966,488 size=700x444
2026-12-02 09:41:53 UTC  READINGS  places=19 letters=37 seen_sha256=1f1d540ff51323b32852b3d78073fc81b79fe35fb471458a5ecee1e7ca20e501
2026-12-02 09:43:48 UTC  APPLY  places=19 changed=6 page_sha256=da7006770398ade11986408390fd76e2b30352a607bb6855f15e896eea2f3715 answers_sha256=1949c34ac3f0b38615ba58d960ec26645873d94557d1bb32c1b388113c6669b8 unknown_commands=0
2026-12-02 09:43:48 UTC  DONE  all conditions hold
2026-12-02 09:48:37 UTC  DONE  all conditions hold
```
