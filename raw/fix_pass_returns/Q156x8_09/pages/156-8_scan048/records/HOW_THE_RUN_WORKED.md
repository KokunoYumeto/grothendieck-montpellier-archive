# How the run worked: Q156x8_09_156-8_048

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_09_156-8_048

Page: cote 156-8, scan 48. Written by tools/done.py from out/progress.log, 2026-12-03 12:14:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 6 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 13 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:07:23 UTC  PLACES  places=21 pictures=6 his=0 placed_by_map=30
2026-12-03 12:08:54 UTC  CROP  P01 P01_c01.jpg scan_box=322,123,426,207 size=700x565
2026-12-03 12:08:54 UTC  CROP  P02 P02_c01.jpg scan_box=828,112,1175,208 size=700x194
2026-12-03 12:08:54 UTC  CROP  P04 P04_c01.jpg scan_box=1257,263,1626,378 size=700x218
2026-12-03 12:08:55 UTC  CROP  P05 P05_c01.jpg scan_box=439,383,655,448 size=700x211
2026-12-03 12:08:55 UTC  CROP  P07 P07_c01.jpg scan_box=437,501,820,600 size=700x181
2026-12-03 12:08:55 UTC  CROP  P08 P08_c01.jpg scan_box=672,565,1056,671 size=700x193
2026-12-03 12:08:55 UTC  CROP  P09 P09_c01.jpg scan_box=374,658,496,741 size=700x476
2026-12-03 12:08:55 UTC  CROP  P10 P10_c01.jpg scan_box=680,710,1127,811 size=700x158
2026-12-03 12:08:55 UTC  CROP  P11 P11_c01.jpg scan_box=1040,768,1126,838 size=700x570
2026-12-03 12:08:55 UTC  CROP  P16 P16_c01.jpg scan_box=669,905,966,983 size=700x184
2026-12-03 12:08:56 UTC  CROP  P17 P17_c01.jpg scan_box=516,954,1108,1084 size=700x154
2026-12-03 12:08:56 UTC  CROP  P17 P17_c02.jpg scan_box=583,1055,1097,1205 size=700x204
2026-12-03 12:09:18 UTC  CROP  P17 P17_c03.jpg scan_box=728,1199,1250,1355 size=700x209
2026-12-03 12:09:18 UTC  CROP  P18 P18_c01.jpg scan_box=1084,1465,1378,1558 size=700x221
2026-12-03 12:09:18 UTC  CROP  P19 P19_c01.jpg scan_box=1394,1452,1641,1543 size=700x258
2026-12-03 12:09:18 UTC  CROP  P20 P20_c01.jpg scan_box=1166,1528,1584,1618 size=700x151
2026-12-03 12:09:18 UTC  CROP  P21 P21_c01.jpg scan_box=286,1605,605,1716 size=700x244
2026-12-03 12:09:19 UTC  CROP  P22 P22_c01.jpg scan_box=879,1608,1530,1725 size=700x126
2026-12-03 12:09:19 UTC  CROP  P23 P23_c01.jpg scan_box=304,1806,838,1931 size=700x164
2026-12-03 12:09:19 UTC  CROP  P23 P23_c02.jpg scan_box=857,1730,1552,1910 size=700x181
2026-12-03 12:09:19 UTC  CROP  P26 P26_c01.jpg scan_box=791,1932,935,2045 size=700x549
2026-12-03 12:09:19 UTC  CROP  P30 P30_c01.jpg scan_box=458,2234,863,2321 size=700x150
2026-12-03 12:09:19 UTC  CROP  P31 P31_c01.jpg scan_box=1260,622,1623,787 size=700x318 on=G02
2026-12-03 12:09:20 UTC  CROP  P33 P33_c01.jpg scan_box=16,1790,384,2281 size=525x700
2026-12-03 12:10:43 UTC  READINGS  places=21 letters=41 seen_sha256=1ba6b691d5a630f10325afce4bd65bb0954f5e0e0322a414c1b4914a96777c94
2026-12-03 12:11:27 UTC  CROP  P02 P02_c02.jpg scan_box=1373,120,1612,198 size=700x228
2026-12-03 12:11:27 UTC  CROP  P30 P30_c02.jpg scan_box=857,2220,1064,2312 size=700x311
2026-12-03 12:14:35 UTC  APPLY  places=21 changed=11 page_sha256=141c836a6d4fae7e1578fde0ab3978d527c90ac36776a8c5fcd581864f194dc0 answers_sha256=55eced910f555e5a7aac4f6507513fa4af45474b436d8a8da0dc1d765b6e0f96 unknown_commands=0
2026-12-03 12:14:36 UTC  DONE  all conditions hold
```
