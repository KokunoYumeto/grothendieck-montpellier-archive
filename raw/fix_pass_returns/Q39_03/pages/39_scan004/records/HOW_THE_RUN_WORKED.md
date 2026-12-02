# How the run worked: Q39_03_39_004

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q39_03_39_004

Page: cote 39, scan 4. Written by tools/done.py from out/progress.log, 2026-12-02 09:48:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 5 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 6 |
| SKELETON | 5 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 15 |
| low | 2 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:12:38 UTC  PLACES  places=25 pictures=6 his=0 placed_by_map=30
2026-12-02 09:13:42 UTC  CROP  P01 P01_c01.jpg scan_box=794,82,886,149 size=700x510
2026-12-02 09:13:42 UTC  CROP  P02 P02_c01.jpg scan_box=1162,117,1544,213 size=700x176
2026-12-02 09:13:42 UTC  CROP  P05 P05_c01.jpg scan_box=657,231,806,303 size=700x338
2026-12-02 09:13:42 UTC  CROP  P06 P06_c01.jpg scan_box=197,346,327,431 size=700x458
2026-12-02 09:13:43 UTC  CROP  P07 P07_c01.jpg scan_box=1073,389,1336,499 size=700x293
2026-12-02 09:13:43 UTC  CROP  P07 P07_c02.jpg scan_box=1312,389,1635,513 size=700x269
2026-12-02 09:13:43 UTC  CROP  P12 P12_c01.jpg scan_box=1056,738,1163,815 size=700x504
2026-12-02 09:13:43 UTC  CROP  P14 P14_c01.jpg scan_box=1179,823,1296,893 size=700x419
2026-12-02 09:13:43 UTC  CROP  P16 P16_c01.jpg scan_box=620,959,710,1035 size=700x591
2026-12-02 09:13:43 UTC  CROP  P17 P17_c01.jpg scan_box=1011,1030,1571,1114 size=700x105
2026-12-02 09:13:44 UTC  CROP  P18 P18_c01.jpg scan_box=563,1176,686,1253 size=700x438
2026-12-02 09:13:44 UTC  CROP  P20 P20_c01.jpg scan_box=238,1408,522,1497 size=700x219
2026-12-02 09:13:44 UTC  CROP  P22 P22_c01.jpg scan_box=780,1713,880,1781 size=700x476
2026-12-02 09:13:44 UTC  CROP  P23 P23_c01.jpg scan_box=557,1845,947,1924 size=700x142
2026-12-02 09:13:44 UTC  CROP  P23 P23_c02.jpg scan_box=1046,1884,1416,1974 size=700x170
2026-12-02 09:13:44 UTC  CROP  P24 P24_c01.jpg scan_box=316,2017,963,2128 size=700x120
2026-12-02 09:13:44 UTC  CROP  P25 P25_c01.jpg scan_box=226,2135,474,2299 size=700x463
2026-12-02 09:13:45 UTC  CROP  P26 P26_c01.jpg scan_box=899,2095,1191,2173 size=700x187
2026-12-02 09:13:45 UTC  CROP  P27 P27_c01.jpg scan_box=417,2176,525,2238 size=700x402
2026-12-02 09:13:45 UTC  CROP  P28 P28_c01.jpg scan_box=863,2120,1312,2193 size=700x114
2026-12-02 09:13:45 UTC  CROP  P29 P29_c01.jpg scan_box=228,2254,426,2323 size=700x244
2026-12-02 09:13:45 UTC  CROP  P30 P30_c01.jpg scan_box=1303,2137,1601,2280 size=700x336
2026-12-02 09:13:45 UTC  CROP  P31 P31_c01.jpg scan_box=31,87,251,331 size=631x700 on=page.jpg
2026-12-02 09:13:45 UTC  CROP  P32 P32_c01.jpg scan_box=55,255,235,538 size=445x700 on=page.jpg
2026-12-02 09:13:46 UTC  CROP  P33 P33_c01.jpg scan_box=35,1048,239,1376 size=435x700 on=page.jpg
2026-12-02 09:13:46 UTC  CROP  P34 P34_c01.jpg scan_box=51,2101,371,2357 size=700x560 on=page.jpg
2026-12-02 09:13:46 UTC  CROP  P35 P35_c01.jpg scan_box=19,2077,475,2349 size=700x418 on=page.jpg
2026-12-02 09:15:43 UTC  CROP  P32 P32_c02.jpg scan_box=11,251,235,626 size=418x700 on=page.jpg
2026-12-02 09:15:43 UTC  CROP  P31 P31_c02.jpg scan_box=7,107,203,423 size=434x700 on=page.jpg
2026-12-02 09:17:05 UTC  READINGS  places=25 letters=49 seen_sha256=a29e235d4162d8c94e89cd62c5331362cdc6abf5a1615a9ad6bca46d7a907f81
2026-12-02 09:18:08 UTC  CROP  P34 P34_c02.jpg scan_box=28,1512,181,1607 size=700x435 on=G04
2026-12-02 09:18:08 UTC  CROP  X01 X01_c01.jpg scan_box=634,1950,726,2015 size=700x495 on=G05
2026-12-02 09:20:52 UTC  APPLY  places=25 changed=14 page_sha256=80711eff9658ba8396423676302a6c76f9cc988c8434d066aa2141179c5d2aae answers_sha256=0002f8ae8adb71498c4f42ba9688d366be4fc537d5b27b373bec2c56ef0642d8 unknown_commands=0
2026-12-02 09:20:52 UTC  DONE  all conditions hold
2026-12-02 09:44:38 UTC  APPLY  places=25 changed=14 page_sha256=80711eff9658ba8396423676302a6c76f9cc988c8434d066aa2141179c5d2aae answers_sha256=204ff8b29553e1b9c029fdac1a987e07910506f212a2260e83bec1e1e4e9ed40 unknown_commands=0
2026-12-02 09:44:38 UTC  DONE  all conditions hold
2026-12-02 09:48:02 UTC  DONE  all conditions hold
```
