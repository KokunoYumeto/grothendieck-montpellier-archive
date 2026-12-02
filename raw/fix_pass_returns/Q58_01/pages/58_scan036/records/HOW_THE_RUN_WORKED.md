# How the run worked: Q58_01_58_036

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q58_01_58_036

Page: cote 58, scan 36. Written by tools/done.py from out/progress.log, 2026-12-02 09:54:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 7 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 4 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 17 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:42:34 UTC  PLACES  places=19 pictures=7 his=0 placed_by_map=21
2026-12-02 09:44:26 UTC  CROP  P01 P01_c01.jpg scan_box=572,71,903,159 size=700x186
2026-12-02 09:44:26 UTC  CROP  P02 P02_c01.jpg scan_box=1099,71,1200,161 size=700x624
2026-12-02 09:44:27 UTC  CROP  P03 P03_c01.jpg scan_box=242,184,376,266 size=700x428
2026-12-02 09:44:27 UTC  CROP  P04 P04_c01.jpg scan_box=1245,295,1386,370 size=700x372
2026-12-02 09:44:27 UTC  CROP  P06 P06_c01.jpg scan_box=272,483,436,569 size=700x367
2026-12-02 09:44:27 UTC  CROP  P06 P06_c02.jpg scan_box=1191,478,1547,616 size=700x271
2026-12-02 09:44:27 UTC  CROP  P07 P07_c01.jpg scan_box=1435,602,1594,685 size=700x365
2026-12-02 09:44:27 UTC  CROP  P08 P08_c01.jpg scan_box=418,743,605,815 size=700x270
2026-12-02 09:44:28 UTC  CROP  P09 P09_c01.jpg scan_box=428,813,552,903 size=700x508
2026-12-02 09:44:28 UTC  CROP  P10 P10_c01.jpg scan_box=317,940,418,1022 size=700x568
2026-12-02 09:44:28 UTC  CROP  P11 P11_c01.jpg scan_box=469,1007,851,1094 size=700x159
2026-12-02 09:44:28 UTC  CROP  P12 P12_c01.jpg scan_box=1424,980,1579,1059 size=700x357
2026-12-02 09:44:28 UTC  CROP  P13 P13_c01.jpg scan_box=544,1085,846,1161 size=700x176
2026-12-02 09:44:28 UTC  CROP  P14 P14_c01.jpg scan_box=1560,1160,1638,1249 size=613x700
2026-12-02 09:44:29 UTC  CROP  P16 P16_c01.jpg scan_box=1317,1492,1475,1589 size=700x430
2026-12-02 09:44:29 UTC  CROP  P17 P17_c01.jpg scan_box=339,1619,426,1705 size=700x692
2026-12-02 09:44:29 UTC  CROP  P18 P18_c01.jpg scan_box=869,1770,1087,1866 size=700x308
2026-12-02 09:44:29 UTC  CROP  P18 P18_c02.jpg scan_box=1157,1774,1479,1865 size=700x198
2026-12-02 09:44:29 UTC  CROP  P19 P19_c01.jpg scan_box=606,1483,729,1567 size=700x478
2026-12-02 09:44:30 UTC  CROP  P20 P20_c01.jpg scan_box=528,1985,952,2063 size=700x129
2026-12-02 09:44:30 UTC  CROP  P20 P20_c02.jpg scan_box=950,1976,1286,2066 size=700x188
2026-12-02 09:44:30 UTC  CROP  P21 P21_c01.jpg scan_box=1241,2042,1648,2128 size=700x148
2026-12-02 09:46:12 UTC  READINGS  places=19 letters=37 seen_sha256=26ff8b052c0fe360c2ef8874d8503c654523c8d54d30e743fa479dbc6cdfdabb
2026-12-02 09:47:56 UTC  CROP  X01 X01_c01.jpg scan_box=1396,304,1592,372 size=700x243 on=G02
2026-12-02 09:47:56 UTC  CROP  X02 X02_c01.jpg scan_box=1036,620,1265,709 size=700x272 on=G03
2026-12-02 09:49:24 UTC  APPLY  places=19 changed=12 page_sha256=7a699a2c8060ce322258456d23f54de36fadba68dbff0b9f8f234105b9ad4b2d answers_sha256=000e158e34135750c2048c9737f66e6d2b7b7230e11bde666afa80e1009b7596 unknown_commands=0
2026-12-02 09:49:24 UTC  DONE  all conditions hold
2026-12-02 09:54:07 UTC  DONE  all conditions hold
```
