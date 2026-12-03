# How the run worked: Q64_26_64_089

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_26_64_089

Page: cote 64, scan 89. Written by tools/done.py from out/progress.log, 2026-12-03 15:31:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 9 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 5 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 11 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:26:20 UTC  PLACES  places=15 pictures=5 his=0 placed_by_map=17
2026-12-03 15:27:43 UTC  CROP  P01 P01_c01.jpg scan_box=270,178,503,291 size=700x339
2026-12-03 15:27:43 UTC  CROP  P02 P02_c01.jpg scan_box=506,393,707,467 size=700x258
2026-12-03 15:27:44 UTC  CROP  P03 P03_c01.jpg scan_box=588,451,1097,573 size=700x168
2026-12-03 15:27:45 UTC  CROP  P04 P04_c01.jpg scan_box=1146,563,1286,674 size=700x555
2026-12-03 15:27:45 UTC  CROP  P05 P05_c01.jpg scan_box=588,727,947,873 size=700x285
2026-12-03 15:27:46 UTC  CROP  P06 P06_c01.jpg scan_box=1160,708,1248,792 size=700x668
2026-12-03 15:27:46 UTC  CROP  P07 P07_c01.jpg scan_box=1012,859,1298,977 size=700x289
2026-12-03 15:27:47 UTC  CROP  P08 P08_c01.jpg scan_box=198,1334,344,1414 size=700x384
2026-12-03 15:27:48 UTC  CROP  P08 P08_c02.jpg scan_box=596,1243,1102,1393 size=700x208
2026-12-03 15:27:48 UTC  CROP  P09 P09_c01.jpg scan_box=422,1560,573,1696 size=700x630
2026-12-03 15:27:49 UTC  CROP  P10 P10_c01.jpg scan_box=821,1545,908,1655 size=554x700
2026-12-03 15:27:49 UTC  CROP  P12 P12_c01.jpg scan_box=833,1672,972,1785 size=700x569
2026-12-03 15:27:50 UTC  CROP  P13 P13_c01.jpg scan_box=1164,1662,1575,1779 size=700x199
2026-12-03 15:27:51 UTC  CROP  P14 P14_c01.jpg scan_box=346,1809,1097,1972 size=700x152
2026-12-03 15:27:51 UTC  CROP  P14 P14_c02.jpg scan_box=1152,1772,1675,1971 size=700x266
2026-12-03 15:27:52 UTC  CROP  P14 P14_c03.jpg scan_box=1161,1973,1662,2208 size=700x328
2026-12-03 15:27:53 UTC  CROP  P15 P15_c01.jpg scan_box=456,2186,712,2315 size=700x353
2026-12-03 15:27:53 UTC  CROP  P16 P16_c01.jpg scan_box=1089,2184,1313,2316 size=700x412
2026-12-03 15:27:54 UTC  CROP  X01 X01_c01.jpg scan_box=906,1539,1175,1634 size=700x247 on=G04
2026-12-03 15:29:14 UTC  CROP  P14 P14_c04.jpg scan_box=1404,2055,1653,2142 size=700x245
2026-12-03 15:29:15 UTC  CROP  P14 P14_c05.jpg scan_box=1442,1894,1575,1967 size=700x384
2026-12-03 15:29:44 UTC  READINGS  places=15 letters=23 seen_sha256=30feece89a0df8d07fa9d9480d61b5c49650ff37336b0cd6f0826a6cc41a012c
2026-12-03 15:30:43 UTC  CROP  X01 X01_c02.jpg scan_box=1100,1022,1219,1081 size=700x347 on=G03
2026-12-03 15:31:53 UTC  APPLY  places=15 changed=13 page_sha256=2fc9e0e4203b3f3ce7392c3aacdfbade3f08491640dcc718aa59f08663c80c02 answers_sha256=675cdef56c98c29f7639763704eed4b6d33f46d01ac66933846df994e9d24821 unknown_commands=0
2026-12-03 15:31:53 UTC  DONE  all conditions hold
```
