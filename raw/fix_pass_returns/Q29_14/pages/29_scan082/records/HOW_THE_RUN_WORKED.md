# How the run worked: Q29_14_29_082

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_14_29_082

Page: cote 29, scan 82. Written by tools/done.py from out/progress.log, 2026-12-03 15:44:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 8 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 9 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 15 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:34:17 UTC  PLACES  places=17 pictures=7 his=8 placed_by_map=17
2026-12-03 15:35:58 UTC  CROP  P01 P01_c01.jpg scan_box=601,47,1151,124 size=700x98
2026-12-03 15:35:58 UTC  CROP  P02 P02_c01.jpg scan_box=816,206,1388,302 size=700x117
2026-12-03 15:35:59 UTC  CROP  P03 P03_c01.jpg scan_box=1295,410,1408,497 size=700x539
2026-12-03 15:36:00 UTC  CROP  P04 P04_c01.jpg scan_box=1515,756,1605,826 size=700x544
2026-12-03 15:36:01 UTC  CROP  P05 P05_c01.jpg scan_box=1085,1032,1475,1121 size=700x160
2026-12-03 15:36:02 UTC  CROP  P06 P06_c01.jpg scan_box=271,1095,355,1164 size=700x575
2026-12-03 15:36:03 UTC  CROP  P07 P07_c01.jpg scan_box=903,1156,1055,1219 size=700x290
2026-12-03 15:36:04 UTC  CROP  P08 P08_c01.jpg scan_box=293,1383,377,1520 size=429x700
2026-12-03 15:36:05 UTC  CROP  P09 P09_c01.jpg scan_box=430,1430,551,1512 size=700x474
2026-12-03 15:36:06 UTC  CROP  P10 P10_c01.jpg scan_box=1464,1499,1589,1585 size=700x482
2026-12-03 15:36:07 UTC  CROP  P11 P11_c01.jpg scan_box=295,1598,394,1658 size=700x424
2026-12-03 15:36:07 UTC  CROP  P12 P12_c01.jpg scan_box=436,1561,621,1662 size=700x382
2026-12-03 15:36:08 UTC  CROP  P13 P13_c01.jpg scan_box=963,1579,1294,1661 size=700x173
2026-12-03 15:36:09 UTC  CROP  P14 P14_c01.jpg scan_box=723,1674,989,1744 size=700x184
2026-12-03 15:36:09 UTC  CROP  P15 P15_c01.jpg scan_box=438,1682,606,1763 size=700x338
2026-12-03 15:36:10 UTC  CROP  P16 P16_c01.jpg scan_box=609,1871,750,1939 size=700x338
2026-12-03 15:37:34 UTC  READINGS  places=17 letters=33 seen_sha256=a33cbfaa7230c25c2f36248143654277365ae18128e24b4f5734c7c8d85e153a
2026-12-03 15:38:42 UTC  CROP  P01 P01_c02.jpg scan_box=169,20,316,157 size=700x652
2026-12-03 15:38:43 UTC  CROP  P03 P03_c02.jpg scan_box=818,425,1250,531 size=700x172
2026-12-03 15:40:39 UTC  CROP  P18 P18_c01.jpg scan_box=598,43,1158,129 size=700x108 on=G01
2026-12-03 15:40:40 UTC  CROP  P03 P03_c03.jpg scan_box=670,841,860,922 size=700x298 on=G04
2026-12-03 15:40:40 UTC  CROP  P19 P19_c01.jpg scan_box=1489,46,1696,163 size=700x396 on=G01
2026-12-03 15:40:41 UTC  CROP  P20 P20_c01.jpg scan_box=550,1776,753,1863 size=700x300 on=G07
2026-12-03 15:43:58 UTC  APPLY-STOPPED  out/extra.tsv, row 1: decided_by is empty or the confidence is not high, medium or low.
2026-12-03 15:44:19 UTC  APPLY  places=17 changed=11 page_sha256=e34b6e6311527b71200b3b6b33ff4f91fce7e5c4998aae4fd4b8b029a90e9116 answers_sha256=24a2c9352b085e8dda829f94a982cc2b7e525d87a41a7e9dec1704ba726b91d0 unknown_commands=0
2026-12-03 15:44:20 UTC  DONE  all conditions hold
```
