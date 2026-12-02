# How the run worked: P84_09_84_051

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P84_09_84_051

Page: cote 84, scan 51. Written by tools/done.py from out/progress.log, 2026-12-02 08:40:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 3 |
| SENSE | 3 |
| SKELETON | 5 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 10 |
| medium | 9 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 7 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:28:19 UTC  PLACES  places=19 pictures=4 his=0 placed_by_map=24
2026-12-02 08:30:30 UTC  CROP  P01 P01_c01.jpg scan_box=545,58,762,148 size=700x290
2026-12-02 08:30:30 UTC  CROP  P04 P04_c01.jpg scan_box=1182,241,1394,342 size=700x333
2026-12-02 08:30:30 UTC  CROP  P07 P07_c01.jpg scan_box=933,438,1087,513 size=700x341
2026-12-02 08:30:30 UTC  CROP  P09 P09_c01.jpg scan_box=604,924,955,1027 size=700x205
2026-12-02 08:30:30 UTC  CROP  P09 P09_c02.jpg scan_box=943,928,1101,1076 size=700x656
2026-12-02 08:30:31 UTC  CROP  P09 P09_c03.jpg scan_box=1172,921,1334,1078 size=700x678
2026-12-02 08:30:31 UTC  CROP  P10 P10_c01.jpg scan_box=546,1034,922,1126 size=700x171
2026-12-02 08:30:31 UTC  CROP  P11 P11_c01.jpg scan_box=652,1123,814,1200 size=700x333
2026-12-02 08:30:31 UTC  CROP  P11 P11_c02.jpg scan_box=903,1105,1069,1193 size=700x371
2026-12-02 08:30:31 UTC  CROP  P12 P12_c01.jpg scan_box=650,1254,755,1345 size=700x607
2026-12-02 08:30:31 UTC  CROP  P13 P13_c01.jpg scan_box=780,1245,984,1344 size=700x340
2026-12-02 08:30:32 UTC  CROP  P13 P13_c02.jpg scan_box=426,1373,901,1490 size=700x172
2026-12-02 08:30:32 UTC  CROP  P13 P13_c03.jpg scan_box=1027,1347,1482,1439 size=700x142
2026-12-02 08:30:32 UTC  CROP  P14 P14_c01.jpg scan_box=346,1591,459,1730 size=569x700
2026-12-02 08:30:32 UTC  CROP  P15 P15_c01.jpg scan_box=709,1668,1074,1765 size=700x186
2026-12-02 08:30:32 UTC  CROP  P16 P16_c01.jpg scan_box=477,1777,1108,1906 size=700x143
2026-12-02 08:30:32 UTC  CROP  P16 P16_c02.jpg scan_box=1110,1740,1479,1921 size=700x343
2026-12-02 08:30:32 UTC  CROP  P18 P18_c01.jpg scan_box=470,1926,711,2024 size=700x285
2026-12-02 08:30:33 UTC  CROP  P20 P20_c01.jpg scan_box=978,1897,1200,2068 size=700x539
2026-12-02 08:30:33 UTC  CROP  P20 P20_c02.jpg scan_box=1206,1897,1469,1998 size=700x269
2026-12-02 08:30:33 UTC  CROP  P21 P21_c01.jpg scan_box=221,2014,399,2194 size=692x700
2026-12-02 08:30:33 UTC  CROP  P21 P21_c02.jpg scan_box=468,2008,821,2225 size=700x430
2026-12-02 08:30:33 UTC  CROP  P22 P22_c01.jpg scan_box=418,2216,688,2311 size=700x246
2026-12-02 08:30:34 UTC  CROP  P23 P23_c01.jpg scan_box=782,2202,862,2287 size=659x700
2026-12-02 08:30:54 UTC  CROP  P09 P09_c04.jpg scan_box=172,600,828,828 size=700x243 on=page.jpg
2026-12-02 08:33:46 UTC  READINGS  places=19 letters=38 seen_sha256=4631d1058187ab2a8229973ba62fbda4a0b7195fc2d66aa4c427845a102cc8ba
2026-12-02 08:39:26 UTC  APPLY  places=19 changed=9 page_sha256=f550510ac7f0355304bb8a4cca63569d528864fdb03f9fd692cb801b78c1af36 answers_sha256=6dbf2e901d66531e1b6a36679fc616afefa8d4face3bc5ad07ee1772af73c85d unknown_commands=0
2026-12-02 08:39:26 UTC  DONE  all conditions hold
2026-12-02 08:40:18 UTC  DONE  all conditions hold
```
