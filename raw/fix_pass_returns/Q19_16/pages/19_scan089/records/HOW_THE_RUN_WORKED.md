# How the run worked: Q19_16_19_089

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q19_16_19_089

Page: cote 19, scan 89. Written by tools/done.py from out/progress.log, 2026-12-02 11:58:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 7 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 15 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:26:36 UTC  PLACES  places=20 pictures=4 his=0 placed_by_map=29
2026-12-02 11:27:40 UTC  CROP  P03 P03_c01.jpg scan_box=1241,36,1442,171 size=700x470
2026-12-02 11:27:41 UTC  CROP  P04 P04_c01.jpg scan_box=493,290,584,376 size=700x662
2026-12-02 11:27:41 UTC  CROP  P05 P05_c01.jpg scan_box=1099,259,1193,327 size=700x506
2026-12-02 11:27:42 UTC  CROP  P06 P06_c01.jpg scan_box=217,374,383,488 size=700x481
2026-12-02 11:27:42 UTC  CROP  P07 P07_c01.jpg scan_box=809,343,906,446 size=659x700
2026-12-02 11:27:43 UTC  CROP  P08 P08_c01.jpg scan_box=1067,360,1161,419 size=700x439
2026-12-02 11:27:43 UTC  CROP  P11 P11_c01.jpg scan_box=1221,579,1385,654 size=700x320
2026-12-02 11:27:43 UTC  CROP  P14 P14_c01.jpg scan_box=1285,686,1481,769 size=700x296
2026-12-02 11:27:44 UTC  CROP  P15 P15_c01.jpg scan_box=1353,759,1524,862 size=700x422
2026-12-02 11:27:44 UTC  CROP  P16 P16_c01.jpg scan_box=201,985,333,1084 size=700x525
2026-12-02 11:27:45 UTC  CROP  P18 P18_c01.jpg scan_box=758,1050,963,1146 size=700x328
2026-12-02 11:27:45 UTC  CROP  P19 P19_c01.jpg scan_box=179,1311,561,1448 size=700x251
2026-12-02 11:27:46 UTC  CROP  P20 P20_c01.jpg scan_box=667,1296,779,1381 size=700x531
2026-12-02 11:27:46 UTC  CROP  P21 P21_c01.jpg scan_box=975,1247,1063,1345 size=629x700
2026-12-02 11:27:47 UTC  CROP  P22 P22_c01.jpg scan_box=1471,1204,1595,1288 size=700x474
2026-12-02 11:27:47 UTC  CROP  P23 P23_c01.jpg scan_box=614,1400,848,1501 size=700x302
2026-12-02 11:27:47 UTC  CROP  P25 P25_c01.jpg scan_box=880,1463,1048,1573 size=700x458
2026-12-02 11:27:48 UTC  CROP  P26 P26_c01.jpg scan_box=1458,1422,1574,1506 size=700x507
2026-12-02 11:27:48 UTC  CROP  P28 P28_c01.jpg scan_box=1456,1513,1577,1603 size=700x521
2026-12-02 11:29:15 UTC  READINGS  places=20 letters=39 seen_sha256=43916363ec0b951e3428d11c6afbb9a41aa0e2eb6adfb2f538cd1dc6dd2fd91b
2026-12-02 11:30:59 UTC  CROP  P19 P19_c02.jpg scan_box=472,1328,583,1403 size=700x473
2026-12-02 11:31:00 UTC  CROP  P24 P24_c01.jpg scan_box=1028,1361,1174,1501 size=700x671
2026-12-02 11:31:00 UTC  CROP  X01 X01_c01.jpg scan_box=1222,254,1480,346 size=700x250 on=G02
2026-12-02 11:32:46 UTC  APPLY  places=20 changed=10 page_sha256=8ff7054ebb020426fdad526786642e19e58ea4c8c0fe35585e1ec93dbd0aeb89 answers_sha256=5b128e2c1b55162ef7670bb5748eebb05a2718054eb357e17bbf30424fc19876 unknown_commands=0
2026-12-02 11:32:46 UTC  DONE  all conditions hold
2026-12-02 11:58:40 UTC  DONE  all conditions hold
```
