# How the run worked: Q102_02_102_011

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q102_02_102_011

Page: cote 102, scan 11. Written by tools/done.py from out/progress.log, 2026-12-02 09:53:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 14 |

| confidence | places |
|---|---|
| high | 19 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 15 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:14:53 UTC  PLACES  places=24 pictures=4 his=0 placed_by_map=25
2026-12-02 09:15:57 UTC  CROP  P01 P01_c01.jpg scan_box=620,253,934,301 size=700x107
2026-12-02 09:15:58 UTC  CROP  P03 P03_c01.jpg scan_box=482,359,654,419 size=700x244
2026-12-02 09:15:58 UTC  CROP  P04 P04_c01.jpg scan_box=1279,364,1444,424 size=700x255
2026-12-02 09:15:58 UTC  CROP  P06 P06_c01.jpg scan_box=541,504,689,585 size=700x383
2026-12-02 09:15:58 UTC  CROP  P07 P07_c01.jpg scan_box=706,504,828,569 size=700x373
2026-12-02 09:15:58 UTC  CROP  P08 P08_c01.jpg scan_box=833,497,964,581 size=700x449
2026-12-02 09:15:58 UTC  CROP  P09 P09_c01.jpg scan_box=1106,502,1260,584 size=700x373
2026-12-02 09:15:59 UTC  CROP  P10 P10_c01.jpg scan_box=986,581,1211,652 size=700x221
2026-12-02 09:15:59 UTC  CROP  P11 P11_c01.jpg scan_box=1094,757,1317,825 size=700x213
2026-12-02 09:15:59 UTC  CROP  P12 P12_c01.jpg scan_box=878,836,990,886 size=700x312
2026-12-02 09:15:59 UTC  CROP  P13 P13_c01.jpg scan_box=965,838,1147,900 size=700x238
2026-12-02 09:15:59 UTC  CROP  P14 P14_c01.jpg scan_box=1139,860,1497,908 size=700x94
2026-12-02 09:15:59 UTC  CROP  P15 P15_c01.jpg scan_box=1298,869,1663,958 size=700x171
2026-12-02 09:15:59 UTC  CROP  P16 P16_c01.jpg scan_box=899,935,1415,987 size=700x71
2026-12-02 09:16:00 UTC  CROP  P17 P17_c01.jpg scan_box=137,906,868,1265 size=700x344 on=page.jpg
2026-12-02 09:16:00 UTC  CROP  P18 P18_c01.jpg scan_box=462,963,633,1014 size=700x209
2026-12-02 09:16:00 UTC  CROP  P19 P19_c01.jpg scan_box=969,952,1221,1011 size=700x164
2026-12-02 09:16:00 UTC  CROP  P20 P20_c01.jpg scan_box=393,1001,682,1094 size=700x225
2026-12-02 09:16:00 UTC  CROP  P21 P21_c01.jpg scan_box=646,1278,895,1330 size=700x146
2026-12-02 09:16:00 UTC  CROP  P22 P22_c01.jpg scan_box=223,1441,712,1517 size=700x109
2026-12-02 09:16:01 UTC  CROP  P24 P24_c01.jpg scan_box=1437,1567,1661,1629 size=700x194
2026-12-02 09:16:01 UTC  CROP  P25 P25_c01.jpg scan_box=252,1750,491,1834 size=700x246
2026-12-02 09:16:01 UTC  CROP  P26 P26_c01.jpg scan_box=1465,422,1683,526 size=700x334 on=page.jpg
2026-12-02 09:17:10 UTC  CROP  P19 P19_c02.jpg scan_box=1139,959,1231,1008 size=700x373
2026-12-02 09:17:10 UTC  CROP  P25 P25_c02.jpg scan_box=701,1682,832,1734 size=700x278
2026-12-02 09:17:53 UTC  READINGS  places=24 letters=48 seen_sha256=4a206171ec5f1529d364ba2b1e236bb2b01572ca77973e645f625d843765d3a9
2026-12-02 09:19:12 UTC  CROP  P15 P15_c02.jpg scan_box=878,826,1442,950 size=700x154
2026-12-02 09:19:58 UTC  CROP  X01 X01_c01.jpg scan_box=958,837,1274,906 size=700x153 on=G02
2026-12-02 09:19:58 UTC  CROP  X02 X02_c01.jpg scan_box=889,897,1532,949 size=700x57 on=G02
2026-12-02 09:21:30 UTC  APPLY-STOPPED  out/extra.tsv, row 1: that stretch lies inside a place of out/places.tsv; decide it in its row there.
2026-12-02 09:22:56 UTC  APPLY  places=24 changed=9 page_sha256=08bc6169d20d25afbb4b022db589034f8d9ef1fd082e64bbaf9cdcfe6543d4e3 answers_sha256=d989b3c64544228953d2761a7d3410ea0d21c6218b30f6a740acc6dd7e7892da unknown_commands=0
2026-12-02 09:22:56 UTC  DONE  all conditions hold
2026-12-02 09:48:22 UTC  DONE  all conditions hold
2026-12-02 09:50:12 UTC  DONE  all conditions hold
2026-12-02 09:53:01 UTC  DONE  all conditions hold
```
