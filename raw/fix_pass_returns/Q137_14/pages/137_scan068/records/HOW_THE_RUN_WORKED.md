# How the run worked: Q137_14_137_068

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q137_14_137_068

Page: cote 137, scan 68. Written by tools/done.py from out/progress.log, 2026-12-03 14:50:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 7 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SKELETON | 6 |
| STROKE | 14 |

| confidence | places |
|---|---|
| high | 13 |
| low | 2 |
| medium | 8 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:28:22 UTC  PLACES  places=23 pictures=4 his=0 placed_by_map=23
2026-12-03 14:30:01 UTC  CROP  P01 P01_c01.jpg scan_box=240,25,1355,199 size=700x109 on=page.jpg
2026-12-03 14:30:01 UTC  CROP  P02 P02_c01.jpg scan_box=644,235,746,310 size=700x515
2026-12-03 14:30:02 UTC  CROP  P02 P02_c02.jpg scan_box=1091,234,1213,308 size=700x425
2026-12-03 14:30:02 UTC  CROP  P03 P03_c01.jpg scan_box=281,324,374,392 size=700x512
2026-12-03 14:30:02 UTC  CROP  P04 P04_c01.jpg scan_box=721,319,912,385 size=700x242
2026-12-03 14:30:02 UTC  CROP  P05 P05_c01.jpg scan_box=313,430,438,499 size=700x386
2026-12-03 14:30:02 UTC  CROP  P07 P07_c01.jpg scan_box=724,410,871,482 size=700x343
2026-12-03 14:30:02 UTC  CROP  P08 P08_c01.jpg scan_box=883,362,1138,437 size=700x206
2026-12-03 14:30:03 UTC  CROP  P09 P09_c01.jpg scan_box=872,419,1015,485 size=700x323
2026-12-03 14:30:03 UTC  CROP  P10 P10_c01.jpg scan_box=1037,391,1466,510 size=700x194 on=page.jpg
2026-12-03 14:30:03 UTC  CROP  P11 P11_c01.jpg scan_box=985,524,1104,590 size=700x388
2026-12-03 14:30:03 UTC  CROP  P12 P12_c01.jpg scan_box=459,692,846,862 size=700x307
2026-12-03 14:30:03 UTC  CROP  P12 P12_c02.jpg scan_box=985,695,1449,777 size=700x124
2026-12-03 14:30:03 UTC  CROP  P13 P13_c01.jpg scan_box=319,789,1009,869 size=700x81
2026-12-03 14:30:03 UTC  CROP  P14 P14_c01.jpg scan_box=330,884,568,965 size=700x238
2026-12-03 14:30:04 UTC  CROP  P15 P15_c01.jpg scan_box=874,879,1047,957 size=700x316
2026-12-03 14:30:04 UTC  CROP  P16 P16_c01.jpg scan_box=448,934,696,1006 size=700x203
2026-12-03 14:30:04 UTC  CROP  P17 P17_c01.jpg scan_box=624,973,1096,1052 size=700x117
2026-12-03 14:30:04 UTC  CROP  P17 P17_c02.jpg scan_box=1130,972,1449,1134 size=700x355
2026-12-03 14:30:04 UTC  CROP  P18 P18_c01.jpg scan_box=441,1121,875,1316 size=700x315
2026-12-03 14:30:04 UTC  CROP  P18 P18_c02.jpg scan_box=982,1113,1438,1304 size=700x293
2026-12-03 14:30:04 UTC  CROP  P19 P19_c01.jpg scan_box=512,1403,820,1536 size=700x302
2026-12-03 14:30:05 UTC  CROP  P19 P19_c02.jpg scan_box=803,1311,1166,1593 size=700x544
2026-12-03 14:30:05 UTC  CROP  P20 P20_c01.jpg scan_box=791,1557,1062,1634 size=700x199
2026-12-03 14:30:05 UTC  CROP  P22 P22_c01.jpg scan_box=867,1863,1265,2035 size=700x303
2026-12-03 14:30:05 UTC  CROP  P22 P22_c02.jpg scan_box=1155,1843,1492,2002 size=700x330 on=page.jpg
2026-12-03 14:30:05 UTC  CROP  P23 P23_c01.jpg scan_box=824,2074,1120,2213 size=700x329
2026-12-03 14:30:05 UTC  CROP  P23 P23_c02.jpg scan_box=1117,2076,1296,2172 size=700x375
2026-12-03 14:30:06 UTC  CROP  P24 P24_c01.jpg scan_box=61,1164,344,1446 size=700x698 on=G03
2026-12-03 14:30:06 UTC  CROP  P25 P25_c01.jpg scan_box=33,2120,151,2227 size=700x635 on=page.jpg
2026-12-03 14:33:20 UTC  READINGS  places=23 letters=45 seen_sha256=8e9b3bb35ceec3ab3739de61795f75df23d6d72511db0599543330d9e090626b
2026-12-03 14:38:51 UTC  APPLY  places=23 changed=12 page_sha256=695f8863a6e3c0320cb37e94bbca6b14ff4b4bab99d88223f542ba1195bcdb71 answers_sha256=bbc7c30a1f050ac2ef1a68f94d9c91b1491061b459b7e39e97d4b1bcdda747c1 unknown_commands=0
2026-12-03 14:38:51 UTC  DONE  all conditions hold
2026-12-03 14:50:50 UTC  DONE  all conditions hold
```
