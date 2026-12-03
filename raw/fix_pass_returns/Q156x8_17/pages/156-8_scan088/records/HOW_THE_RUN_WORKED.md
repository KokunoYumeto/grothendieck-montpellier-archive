# How the run worked: Q156x8_17_156-8_088

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_17_156-8_088

Page: cote 156-8, scan 88. Written by tools/done.py from out/progress.log, 2026-12-03 14:19:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 7 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 15 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 8 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:01:21 UTC  PLACES  places=19 pictures=4 his=0 placed_by_map=21
2026-12-03 14:02:00 UTC  CROP  P01 P01_c01.jpg scan_box=925,125,1101,205 size=700x318
2026-12-03 14:02:00 UTC  CROP  P02 P02_c01.jpg scan_box=698,313,945,421 size=700x306
2026-12-03 14:02:01 UTC  CROP  P02 P02_c02.jpg scan_box=1010,299,1350,414 size=700x237
2026-12-03 14:02:01 UTC  CROP  P03 P03_c01.jpg scan_box=910,406,1068,493 size=700x385
2026-12-03 14:02:01 UTC  CROP  P04 P04_c01.jpg scan_box=559,510,737,596 size=700x338
2026-12-03 14:02:01 UTC  CROP  P07 P07_c01.jpg scan_box=294,1033,698,1139 size=700x184
2026-12-03 14:02:01 UTC  CROP  P08 P08_c01.jpg scan_box=585,1112,855,1193 size=700x210
2026-12-03 14:02:01 UTC  CROP  P09 P09_c01.jpg scan_box=299,1223,457,1308 size=700x377
2026-12-03 14:02:02 UTC  CROP  P10 P10_c01.jpg scan_box=458,1299,715,1398 size=700x270
2026-12-03 14:02:02 UTC  CROP  P11 P11_c01.jpg scan_box=1257,1249,1664,1334 size=700x146
2026-12-03 14:02:02 UTC  CROP  P13 P13_c01.jpg scan_box=649,1542,845,1633 size=700x325
2026-12-03 14:02:02 UTC  CROP  P13 P13_c02.jpg scan_box=984,1488,1637,1586 size=700x105
2026-12-03 14:02:02 UTC  CROP  P14 P14_c01.jpg scan_box=1171,1582,1329,1662 size=700x354
2026-12-03 14:02:02 UTC  CROP  P15 P15_c01.jpg scan_box=657,1757,920,1869 size=700x298
2026-12-03 14:02:03 UTC  CROP  P16 P16_c01.jpg scan_box=274,1855,618,2072 size=700x442
2026-12-03 14:02:03 UTC  CROP  P17 P17_c01.jpg scan_box=630,1852,852,1974 size=700x385
2026-12-03 14:02:03 UTC  CROP  P17 P17_c02.jpg scan_box=1154,1839,1487,1930 size=700x191
2026-12-03 14:02:03 UTC  CROP  P18 P18_c01.jpg scan_box=910,1962,1072,2081 size=700x514
2026-12-03 14:02:03 UTC  CROP  P18 P18_c02.jpg scan_box=1426,1958,1611,2040 size=700x310
2026-12-03 14:02:03 UTC  CROP  P19 P19_c01.jpg scan_box=369,2168,509,2236 size=700x340
2026-12-03 14:02:04 UTC  CROP  P19 P19_c02.jpg scan_box=763,2132,1015,2229 size=700x269
2026-12-03 14:02:04 UTC  CROP  P21 P21_c01.jpg scan_box=1323,2215,1658,2306 size=700x190
2026-12-03 14:02:04 UTC  CROP  P21 P21_c02.jpg scan_box=1056,2290,1171,2335 size=700x274
2026-12-03 14:02:54 UTC  READINGS  places=19 letters=37 seen_sha256=08293ff1c2102bc40217520e95e8dc2f4a4959f0425a6f4a592139d3f1a7d86f
2026-12-03 14:04:26 UTC  APPLY  places=19 changed=9 page_sha256=fa0014ea2772b9bbc1a9d9a9a4238786f2b2dcbfa5ff1dbf791cbc9080eced8a answers_sha256=0d9997bc068e0e247da27d4600543bed7f52081976f99d680427145cbb8bed0f unknown_commands=0
2026-12-03 14:04:26 UTC  DONE  all conditions hold
2026-12-03 14:19:51 UTC  DONE  all conditions hold
```
