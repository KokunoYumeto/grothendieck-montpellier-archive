# How the run worked: Q107_03_107_006

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q107_03_107_006

Page: cote 107, scan 6. Written by tools/done.py from out/progress.log, 2026-12-02 19:49:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 9 |
| medium | 3 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:43:21 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=17
2026-12-02 19:44:49 UTC  CROP  P01 P01_c01.jpg scan_box=233,103,868,201 size=700x108
2026-12-02 19:44:50 UTC  CROP  P03 P03_c01.jpg scan_box=1837,99,1949,201 size=700x638
2026-12-02 19:44:50 UTC  CROP  P04 P04_c01.jpg scan_box=645,249,1121,362 size=700x166
2026-12-02 19:44:51 UTC  CROP  P05 P05_c01.jpg scan_box=635,364,848,454 size=700x296
2026-12-02 19:44:51 UTC  CROP  P06 P06_c01.jpg scan_box=1067,447,1202,554 size=700x555
2026-12-02 19:44:52 UTC  CROP  P08 P08_c01.jpg scan_box=808,583,1316,690 size=700x147
2026-12-02 19:44:52 UTC  CROP  P11 P11_c01.jpg scan_box=1076,959,1386,1066 size=700x242
2026-12-02 19:44:53 UTC  CROP  P12 P12_c01.jpg scan_box=1314,1053,1555,1188 size=700x392
2026-12-02 19:44:53 UTC  CROP  P13 P13_c01.jpg scan_box=878,1301,1293,1389 size=700x148
2026-12-02 19:44:54 UTC  CROP  P15 P15_c01.jpg scan_box=789,1401,1221,1531 size=700x211
2026-12-02 19:44:54 UTC  CROP  P15 P15_c02.jpg scan_box=1414,1392,1844,1546 size=700x251
2026-12-02 19:44:55 UTC  CROP  P17 P17_c01.jpg scan_box=676,1917,1225,2189 size=700x347
2026-12-02 19:44:55 UTC  CROP  P17 P17_c02.jpg scan_box=945,2189,1447,2344 size=700x216
2026-12-02 19:44:56 UTC  CROP  P17 P17_c03.jpg scan_box=1593,2144,1945,2282 size=700x274
2026-12-02 19:44:56 UTC  CROP  P19 P19_c01.jpg scan_box=1818,1797,2185,1918 size=700x231 on=G04
2026-12-02 19:44:56 UTC  CROP  P19 P19_c02.jpg scan_box=1710,2280,2019,2514 size=700x530 on=G04
2026-12-02 19:45:51 UTC  READINGS  places=12 letters=23 seen_sha256=93242b01454101b3fdbed2ad94c82ff84b9bc284535e593309fa85ed9edecd96
2026-12-02 19:47:16 UTC  CROP  X01 X01_c01.jpg scan_box=1174,1536,1683,1655 size=700x164 on=G04
2026-12-02 19:49:10 UTC  APPLY  places=12 changed=9 page_sha256=579e93217ab2e330930bc2d855b04793e13ed918e0f339887454b01cd687f9e2 answers_sha256=551a6730f04a7bfa95017e87be311ec0a954ca529b6d1515adb56ee6db50530f unknown_commands=0
2026-12-02 19:49:10 UTC  DONE  all conditions hold
```
