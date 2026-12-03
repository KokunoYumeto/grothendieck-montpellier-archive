# How the run worked: Q156x9_27_156-9_138

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_27_156-9_138

Page: cote 156-9, scan 138. Written by tools/done.py from out/progress.log, 2026-12-03 15:11:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 12 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:04:01 UTC  PLACES  places=19 pictures=4 his=0 placed_by_map=22
2026-12-03 15:05:13 UTC  CROP  P01 P01_c01.jpg scan_box=263,93,764,216 size=700x172
2026-12-03 15:05:13 UTC  CROP  P02 P02_c01.jpg scan_box=772,232,1062,336 size=700x251
2026-12-03 15:05:13 UTC  CROP  P03 P03_c01.jpg scan_box=1122,236,1203,330 size=603x700
2026-12-03 15:05:13 UTC  CROP  P04 P04_c01.jpg scan_box=545,657,777,849 size=700x579
2026-12-03 15:05:14 UTC  CROP  P04 P04_c02.jpg scan_box=876,655,1007,839 size=498x700
2026-12-03 15:05:14 UTC  CROP  P06 P06_c01.jpg scan_box=689,983,778,1059 size=700x598
2026-12-03 15:05:14 UTC  CROP  P07 P07_c01.jpg scan_box=1158,1040,1390,1189 size=700x450
2026-12-03 15:05:14 UTC  CROP  P08 P08_c01.jpg scan_box=1046,1155,1346,1221 size=700x154
2026-12-03 15:05:14 UTC  CROP  P10 P10_c01.jpg scan_box=635,1303,860,1383 size=700x249
2026-12-03 15:05:15 UTC  CROP  P12 P12_c01.jpg scan_box=452,1363,794,1454 size=700x186
2026-12-03 15:05:15 UTC  CROP  P13 P13_c01.jpg scan_box=933,1347,1484,1430 size=700x105
2026-12-03 15:05:15 UTC  CROP  P15 P15_c01.jpg scan_box=459,1427,870,1532 size=700x179
2026-12-03 15:05:15 UTC  CROP  P16 P16_c01.jpg scan_box=566,1496,1165,1606 size=700x129
2026-12-03 15:05:15 UTC  CROP  P17 P17_c01.jpg scan_box=551,1627,780,1721 size=700x287
2026-12-03 15:05:16 UTC  CROP  P18 P18_c01.jpg scan_box=857,1623,1080,1712 size=700x279
2026-12-03 15:05:16 UTC  CROP  P19 P19_c01.jpg scan_box=1058,1622,1270,1706 size=700x277
2026-12-03 15:05:16 UTC  CROP  P20 P20_c01.jpg scan_box=479,2025,743,2139 size=700x302
2026-12-03 15:05:16 UTC  CROP  P20 P20_c02.jpg scan_box=808,2017,1079,2143 size=700x325
2026-12-03 15:05:16 UTC  CROP  P21 P21_c01.jpg scan_box=1047,2188,1175,2246 size=700x317
2026-12-03 15:05:17 UTC  CROP  P22 P22_c01.jpg scan_box=557,2252,743,2338 size=700x324
2026-12-03 15:05:17 UTC  CROP  P23 P23_c01.jpg scan_box=11,1516,627,2111 size=700x676 on=page.jpg
2026-12-03 15:07:04 UTC  READINGS  places=19 letters=36 seen_sha256=54e31f65b66d72347ad93f971d9d38a487a8becf4c98734fabc0a91cbc73c1ec
2026-12-03 15:07:50 UTC  CROP  P17 P17_c02.jpg scan_box=262,1622,554,1751 size=700x309
2026-12-03 15:07:50 UTC  CROP  P23 P23_c02.jpg scan_box=167,1548,603,1951 size=700x647 on=page.jpg
2026-12-03 15:11:10 UTC  APPLY  places=19 changed=8 page_sha256=258a8db0ab2a57682ab3bf89da96e05d2c234edf32d5da56390c3c0b9860eb40 answers_sha256=cd7148fc9e665d0b9a7c5984d2d77aacdda139e2c895dc5289e6d7187535008f unknown_commands=0
2026-12-03 15:11:11 UTC  DONE  all conditions hold
```
