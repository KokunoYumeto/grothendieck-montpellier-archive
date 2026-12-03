# How the run worked: Q57_07_57_055

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_07_57_055

Page: cote 57, scan 55. Written by tools/done.py from out/progress.log, 2026-12-03 14:22:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 3 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 6 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| low | 5 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:16:30 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=24
2026-12-03 14:18:31 UTC  CROP  P01 P01_c01.jpg scan_box=281,77,679,145 size=700x120
2026-12-03 14:18:31 UTC  CROP  P02 P02_c01.jpg scan_box=912,392,1282,473 size=700x153
2026-12-03 14:18:31 UTC  CROP  P04 P04_c01.jpg scan_box=1054,474,1427,561 size=700x163 on=G01
2026-12-03 14:18:32 UTC  CROP  P05 P05_c01.jpg scan_box=362,641,597,724 size=700x247
2026-12-03 14:18:32 UTC  CROP  P07 P07_c01.jpg scan_box=386,966,481,1020 size=700x398
2026-12-03 14:18:32 UTC  CROP  P08 P08_c01.jpg scan_box=832,900,1488,1009 size=700x116
2026-12-03 14:18:32 UTC  CROP  P09 P09_c01.jpg scan_box=1236,912,1562,968 size=700x120
2026-12-03 14:18:32 UTC  CROP  P10 P10_c01.jpg scan_box=390,1025,518,1097 size=700x394
2026-12-03 14:18:32 UTC  CROP  P12 P12_c01.jpg scan_box=921,1066,1539,1136 size=700x79
2026-12-03 14:18:32 UTC  CROP  P13 P13_c01.jpg scan_box=508,1221,766,1297 size=700x206
2026-12-03 14:18:33 UTC  CROP  P16 P16_c01.jpg scan_box=923,1413,1026,1464 size=700x347
2026-12-03 14:18:33 UTC  CROP  P18 P18_c01.jpg scan_box=837,1519,1370,1598 size=700x104
2026-12-03 14:18:33 UTC  CROP  P22 P22_c01.jpg scan_box=774,1690,1039,1787 size=700x256
2026-12-03 14:18:33 UTC  CROP  P23 P23_c01.jpg scan_box=1086,1703,1265,1753 size=700x196
2026-12-03 14:18:33 UTC  CROP  P24 P24_c01.jpg scan_box=1156,1784,1370,1872 size=700x288
2026-12-03 14:18:33 UTC  CROP  X01 X01_c01.jpg scan_box=1193,1698,1283,1739 size=700x319 on=G05
2026-12-03 14:20:07 UTC  READINGS  places=14 letters=28 seen_sha256=39ef2dfa4cb5d2768892e0f0842ee8142db6184a4602116adc02ff027063fa56
2026-12-03 14:22:38 UTC  APPLY  places=14 changed=8 page_sha256=fefb5434508d9f3c8b97c6930d360b857b6c47fb193d6fb23a5486ab0e8c6bfc answers_sha256=a5eb11576abb16c1300e62b5ff681da814d4d90421122bd9eace4e83b132ac99 unknown_commands=0
2026-12-03 14:22:38 UTC  DONE  all conditions hold
```
