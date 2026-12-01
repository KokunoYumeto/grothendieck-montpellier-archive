# How the run worked: FIXA73_83_168

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA73_83_168

Page: cote 83, scan 168. Written by tools/done.py from out/progress.log, 2026-12-01 11:35:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 7 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 5 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 7 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 8 |
| low | 4 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 11:07:25 UTC  PLACES  places=19 pictures=5 his=0 placed_by_map=0
2026-12-01 11:07:45 UTC  CROP  P01 P01_c01.jpg scan_box=339,266,485,366 size=700x479
2026-12-01 11:07:45 UTC  CROP  P02 P02_c01.jpg scan_box=897,294,957,354 size=700x700
2026-12-01 11:07:45 UTC  CROP  P03 P03_c01.jpg scan_box=1099,399,1275,461 size=700x247
2026-12-01 11:07:45 UTC  CROP  P04 P04_c01.jpg scan_box=263,510,454,596 size=700x315
2026-12-01 11:07:45 UTC  CROP  P05 P05_c01.jpg scan_box=601,608,760,688 size=700x352
2026-12-01 11:07:46 UTC  CROP  P06 P06_c01.jpg scan_box=1199,586,1583,709 size=700x224
2026-12-01 11:07:46 UTC  CROP  P07 P07_c01.jpg scan_box=439,736,512,813 size=664x700
2026-12-01 11:07:46 UTC  CROP  P08 P08_c01.jpg scan_box=550,717,771,798 size=700x257
2026-12-01 11:07:46 UTC  CROP  P09 P09_c01.jpg scan_box=1081,702,1171,782 size=700x622
2026-12-01 11:09:47 UTC  CROP  P10 P10_c01.jpg scan_box=955,780,1086,859 size=700x422 on=G02
2026-12-01 11:09:47 UTC  CROP  P11 P11_c01.jpg scan_box=261,985,373,1082 size=700x606
2026-12-01 11:09:47 UTC  CROP  P11 P11_c02.jpg scan_box=486,963,684,1036 size=700x258
2026-12-01 11:09:47 UTC  CROP  P12 P12_c01.jpg scan_box=799,1225,961,1325 size=700x432 on=G03
2026-12-01 11:09:47 UTC  CROP  P12 P12_c02.jpg scan_box=1199,1180,1399,1300 size=700x420 on=page
2026-12-01 11:09:47 UTC  CROP  P13 P13_c01.jpg scan_box=905,1381,1017,1470 size=700x556
2026-12-01 11:09:48 UTC  CROP  P16 P16_c01.jpg scan_box=267,1994,641,2078 size=700x157
2026-12-01 11:09:48 UTC  CROP  P17 P17_c01.jpg scan_box=685,2011,785,2097 size=700x602
2026-12-01 11:09:48 UTC  CROP  P18 P18_c01.jpg scan_box=1352,1998,1444,2070 size=700x548
2026-12-01 11:10:10 UTC  CROP  P03 P03_c02.jpg scan_box=417,639,553,689 size=700x257 on=G01
2026-12-01 11:10:11 UTC  CROP  P08 P08_c02.jpg scan_box=702,730,759,775 size=700x553
2026-12-01 11:10:11 UTC  CROP  P12 P12_c03.jpg scan_box=1081,1222,1181,1309 size=700x609 on=G03
2026-12-01 11:10:11 UTC  CROP  P12 P12_c04.jpg scan_box=964,1235,1060,1407 size=391x700 on=page
2026-12-01 11:10:11 UTC  CROP  P19 P19_c01.jpg scan_box=33,1301,378,1457 size=700x317
2026-12-01 11:11:01 UTC  READINGS  places=19 letters=35 seen_sha256=a468c2cc3464a94a61a8414b154b6f2d14e41d53a14578cf91ae326530bbe989
2026-12-01 11:11:33 UTC  CROP  P01 P01_c02.jpg scan_box=349,270,420,357 size=571x700
2026-12-01 11:11:33 UTC  CROP  P03 P03_c03.jpg scan_box=1099,398,1295,459 size=700x218
2026-12-01 11:11:33 UTC  CROP  P12 P12_c05.jpg scan_box=809,1191,988,1331 size=700x547 on=page
2026-12-01 11:11:33 UTC  CROP  P12 P12_c06.jpg scan_box=490,1235,733,1423 size=700x542 on=page
2026-12-01 11:11:33 UTC  CROP  P17 P17_c02.jpg scan_box=697,2003,839,2095 size=700x454
2026-12-01 11:11:33 UTC  CROP  P19 P19_c02.jpg scan_box=46,1385,327,1472 size=700x217
2026-12-01 11:12:24 UTC  APPLY  places=19 changed=11 page_sha256=3eb1c4bfc7d18b70e7c67a0b00177cd5f2552b7af9f82ef2a72a8027a48174ea answers_sha256=07de98fc9ca1db19574b89609388c5fbd41a98c0b16b298f067f89039d3ac505 unknown_commands=0
2026-12-01 11:12:35 UTC  CROP  P08 P08_c03.jpg scan_box=606,744,690,775 size=700x258
2026-12-01 11:12:54 UTC  DONE  all conditions hold
2026-12-01 11:35:57 UTC  DONE  all conditions hold
```
