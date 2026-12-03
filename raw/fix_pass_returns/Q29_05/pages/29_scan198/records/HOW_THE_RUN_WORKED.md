# How the run worked: Q29_05_29_198

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_05_29_198

Page: cote 29, scan 198. Written by tools/done.py from out/progress.log, 2026-12-03 09:05:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 3 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 17 |
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 18 |
| low | 4 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 17 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:59:40 UTC  PLACES  places=26 pictures=5 his=3 placed_by_map=51
2026-12-03 09:00:57 UTC  CROP  P02 P02_c01.jpg scan_box=1357,17,1659,92 size=700x174
2026-12-03 09:00:57 UTC  CROP  P05 P05_c01.jpg scan_box=1458,140,1682,218 size=700x244
2026-12-03 09:00:57 UTC  CROP  P07 P07_c01.jpg scan_box=410,277,576,345 size=700x287
2026-12-03 09:00:58 UTC  CROP  P10 P10_c01.jpg scan_box=673,419,907,496 size=700x230
2026-12-03 09:00:58 UTC  CROP  P11 P11_c01.jpg scan_box=1171,405,1565,475 size=700x124
2026-12-03 09:00:58 UTC  CROP  P13 P13_c01.jpg scan_box=1543,462,1652,534 size=700x462
2026-12-03 09:00:58 UTC  CROP  P14 P14_c01.jpg scan_box=249,604,497,675 size=700x200
2026-12-03 09:00:58 UTC  CROP  P15 P15_c01.jpg scan_box=1171,561,1567,640 size=700x140
2026-12-03 09:00:58 UTC  CROP  P16 P16_c01.jpg scan_box=1466,541,1653,638 size=700x363
2026-12-03 09:00:58 UTC  CROP  P17 P17_c01.jpg scan_box=839,652,1097,726 size=700x201
2026-12-03 09:00:58 UTC  CROP  P19 P19_c01.jpg scan_box=227,709,547,821 size=700x245
2026-12-03 09:00:59 UTC  CROP  P27 P27_c01.jpg scan_box=1376,827,1474,921 size=700x671
2026-12-03 09:00:59 UTC  CROP  P28 P28_c01.jpg scan_box=867,939,1011,998 size=700x287
2026-12-03 09:00:59 UTC  CROP  P29 P29_c01.jpg scan_box=1002,933,1342,995 size=700x128
2026-12-03 09:00:59 UTC  CROP  P31 P31_c01.jpg scan_box=283,1131,576,1239 size=700x258
2026-12-03 09:00:59 UTC  CROP  P32 P32_c01.jpg scan_box=608,1132,735,1209 size=700x424
2026-12-03 09:00:59 UTC  CROP  P34 P34_c01.jpg scan_box=1244,1161,1339,1287 size=528x700
2026-12-03 09:00:59 UTC  CROP  P35 P35_c01.jpg scan_box=286,1300,647,1442 size=700x275
2026-12-03 09:01:00 UTC  CROP  P37 P37_c01.jpg scan_box=432,1417,704,1525 size=700x278
2026-12-03 09:01:00 UTC  CROP  P38 P38_c01.jpg scan_box=425,1564,545,1635 size=700x414
2026-12-03 09:01:00 UTC  CROP  P44 P44_c01.jpg scan_box=498,1771,1025,1849 size=700x104
2026-12-03 09:01:00 UTC  CROP  P48 P48_c01.jpg scan_box=805,1859,1068,1939 size=700x213
2026-12-03 09:01:00 UTC  CROP  P50 P50_c01.jpg scan_box=854,1905,1074,1981 size=700x242
2026-12-03 09:01:00 UTC  CROP  P30 P30_c01.jpg scan_box=743,1021,1032,1101 size=700x194
2026-12-03 09:01:00 UTC  CROP  X01 X01_c01.jpg scan_box=675,664,844,731 size=700x278 on=G02
2026-12-03 09:02:18 UTC  READINGS  places=26 letters=51 seen_sha256=c29ca8a07612b336cca669cdf8e08de960b8a31f48057c744ff68c090ea008eb
2026-12-03 09:03:45 UTC  CROP  P05 P05_c02.jpg scan_box=1229,132,1448,208 size=700x243
2026-12-03 09:03:45 UTC  CROP  P44 P44_c02.jpg scan_box=511,1770,687,1843 size=700x290
2026-12-03 09:03:45 UTC  CROP  P52 P52_c01.jpg scan_box=11,1310,172,1961 size=173x700 on=page.jpg
2026-12-03 09:05:49 UTC  APPLY  places=26 changed=6 page_sha256=ca2470d0ade6a3b9a46f0f7729d358f366972732f39971655b4bb26b4d463dcb answers_sha256=1f78b318eb96e43e0f0bcb08bed37feb90f0189941a1a53609dd4c1be28c28d7 unknown_commands=0
2026-12-03 09:05:50 UTC  DONE  all conditions hold
```
