# How the run worked: Q63_01_63_036

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q63_01_63_036

Page: cote 63, scan 36. Written by tools/done.py from out/progress.log, 2026-12-03 08:26:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 1 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 7 |
| SENSE | 4 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 13 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:08:01 UTC  PLACES  places=13 pictures=6 his=0 placed_by_map=17
2026-12-03 08:09:37 UTC  CROP  P04 P04_c01.jpg scan_box=1162,425,1557,518 size=700x165
2026-12-03 08:09:37 UTC  CROP  P05 P05_c01.jpg scan_box=606,515,920,574 size=700x132
2026-12-03 08:09:37 UTC  CROP  P11 P11_c01.jpg scan_box=765,1390,1156,1483 size=700x166
2026-12-03 08:09:37 UTC  CROP  P12 P12_c01.jpg scan_box=623,1883,844,1955 size=700x228
2026-12-03 08:09:37 UTC  CROP  P16 P16_c01.jpg scan_box=306,2216,644,2330 size=700x236
2026-12-03 08:09:38 UTC  CROP  P17 P17_c01.jpg scan_box=1000,2145,1404,2252 size=700x185
2026-12-03 08:09:38 UTC  CROP  P18 P18_c01.jpg scan_box=1072,943,1171,996 size=700x375 on=G02
2026-12-03 08:09:38 UTC  CROP  P19 P19_c01.jpg scan_box=11,1350,231,1508 size=700x503 on=G04
2026-12-03 08:09:38 UTC  CROP  P21 P21_c01.jpg scan_box=27,1345,223,1436 size=700x325 on=G04
2026-12-03 08:09:38 UTC  CROP  P22 P22_c01.jpg scan_box=1088,1311,1130,1369 size=507x700 on=G04
2026-12-03 08:09:38 UTC  CROP  P23 P23_c01.jpg scan_box=15,1501,236,1593 size=700x291 on=G04
2026-12-03 08:09:39 UTC  CROP  P25 P25_c01.jpg scan_box=844,1757,1126,1887 size=700x323 on=G05
2026-12-03 08:09:39 UTC  CROP  P28 P28_c01.jpg scan_box=65,2235,318,2383 size=700x409 on=G06
2026-12-03 08:09:39 UTC  CROP  X01 X01_c01.jpg scan_box=295,670,490,744 size=700x266 on=G02
2026-12-03 08:10:17 UTC  CROP  P28 P28_c02.jpg scan_box=1466,2135,1680,2256 size=700x396 on=G06
2026-12-03 08:11:09 UTC  READINGS  places=13 letters=13 seen_sha256=10fcbc1b3fcbe9f5e03f3aa90cf3c12afd9df93ac9cf50183b181216cb38c57c
2026-12-03 08:12:22 UTC  CROP-REFUSED  P18 used=15 cap=15
2026-12-03 08:14:30 UTC  APPLY  places=13 changed=4 page_sha256=ea907bafb222f915ca420e4e62909a81096cc2239d32476367003e644ab4aca2 answers_sha256=07bdcc9e475016af5e4a955353226e5ffc116326147f493c48a0f4455167c7a9 unknown_commands=0
2026-12-03 08:14:30 UTC  DONE  all conditions hold
2026-12-03 08:26:39 UTC  DONE  all conditions hold
```
