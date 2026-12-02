# How the run worked: Q54_01_54_003

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q54_01_54_003

Page: cote 54, scan 3. Written by tools/done.py from out/progress.log, 2026-12-02 09:15:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 8 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 3 |
| SKELETON | 5 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 11 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:35:56 UTC  PLACES  places=17 pictures=4 his=0 placed_by_map=21
2026-12-02 08:37:26 UTC  CROP  P01 P01_c01.jpg scan_box=950,113,1212,207 size=700x251
2026-12-02 08:37:26 UTC  CROP  P02 P02_c01.jpg scan_box=471,275,569,337 size=700x443
2026-12-02 08:37:26 UTC  CROP  P03 P03_c01.jpg scan_box=514,330,633,421 size=700x535
2026-12-02 08:37:26 UTC  CROP  P03 P03_c02.jpg scan_box=657,335,925,417 size=700x214
2026-12-02 08:37:26 UTC  CROP  P04 P04_c01.jpg scan_box=645,498,839,597 size=700x357
2026-12-02 08:37:27 UTC  CROP  P04 P04_c02.jpg scan_box=339,493,528,596 size=700x381
2026-12-02 08:37:27 UTC  CROP  P05 P05_c01.jpg scan_box=205,673,731,744 size=700x94 on=G02
2026-12-02 08:37:27 UTC  CROP  P06 P06_c01.jpg scan_box=1377,666,1664,732 size=700x161 on=G02
2026-12-02 08:37:27 UTC  CROP  P08 P08_c01.jpg scan_box=1098,723,1497,826 size=700x181
2026-12-02 08:37:27 UTC  CROP  P09 P09_c01.jpg scan_box=239,877,535,936 size=700x140
2026-12-02 08:37:28 UTC  CROP  P09 P09_c02.jpg scan_box=456,822,809,900 size=700x155
2026-12-02 08:37:28 UTC  CROP  P10 P10_c01.jpg scan_box=629,881,716,917 size=700x290
2026-12-02 08:37:28 UTC  CROP  P11 P11_c01.jpg scan_box=434,961,600,1061 size=700x422
2026-12-02 08:38:09 UTC  CROP  P12 P12_c01.jpg scan_box=379,1209,770,1320 size=700x199 on=page.jpg
2026-12-02 08:38:09 UTC  CROP  P12 P12_c02.jpg scan_box=727,1205,1195,1324 size=700x178 on=page.jpg
2026-12-02 08:38:10 UTC  CROP  P14 P14_c01.jpg scan_box=840,1449,1037,1518 size=700x245
2026-12-02 08:38:10 UTC  CROP  P16 P16_c01.jpg scan_box=979,1664,1227,1742 size=700x220
2026-12-02 08:38:10 UTC  CROP  P18 P18_c01.jpg scan_box=477,1884,624,1955 size=700x338 on=G04
2026-12-02 08:38:10 UTC  CROP  P19 P19_c01.jpg scan_box=255,2007,568,2111 size=700x233
2026-12-02 08:38:11 UTC  CROP  P22 P22_c01.jpg scan_box=1183,509,1622,564 size=700x88 on=G01
2026-12-02 08:38:11 UTC  CROP  P23 P23_c01.jpg scan_box=1213,566,1652,638 size=700x115 on=G01
2026-12-02 08:38:37 UTC  CROP  P22 P22_c02.jpg scan_box=52,518,157,626 size=681x700 on=G01
2026-12-02 08:38:37 UTC  CROP  P23 P23_c02.jpg scan_box=1281,119,1698,213 size=700x158 on=G01
2026-12-02 08:39:42 UTC  READINGS  places=17 letters=30 seen_sha256=baec6f3dc71090ee9acce494fbe3051fcd13613ba14d8103e67169e07108c1b6
2026-12-02 08:41:24 UTC  CROP  P18 P18_c02.jpg scan_box=1071,1873,1240,1952 size=700x327 on=G04
2026-12-02 08:41:24 UTC  CROP  P01 P01_c02.jpg scan_box=1279,113,1383,202 size=700x599
2026-12-02 08:44:11 UTC  APPLY  places=17 changed=13 page_sha256=a6d3fd7a89b4c1661e81bb90690058c71d0f2f55bf0cca5c189642cc6ed9c0c7 answers_sha256=9ab73210c5a4e0c3407f24a34f2ad0822b5b545ea31d2387fb1e16620ca62bb1 unknown_commands=0
2026-12-02 08:44:11 UTC  DONE  all conditions hold
2026-12-02 09:14:52 UTC  APPLY  places=17 changed=13 page_sha256=a6d3fd7a89b4c1661e81bb90690058c71d0f2f55bf0cca5c189642cc6ed9c0c7 answers_sha256=d2bfb3c5a6cf1ad094b8f182605b1d4dba20fdc2b457cb10ebc014314caf2ae1 unknown_commands=0
2026-12-02 09:14:53 UTC  DONE  all conditions hold
2026-12-02 09:15:55 UTC  DONE  all conditions hold
```
