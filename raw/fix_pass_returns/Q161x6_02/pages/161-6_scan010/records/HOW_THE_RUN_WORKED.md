# How the run worked: Q161x6_02_161-6_010

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x6_02_161-6_010

Page: cote 161-6, scan 10. Written by tools/done.py from out/progress.log, 2026-12-02 12:56:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 4 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 9 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 9 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 13 |
| low | 3 |
| medium | 9 |

Flags (out/flags.tsv): 9.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 18 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:25:30 UTC  PLACES  places=25 pictures=6 his=0 placed_by_map=51
2026-12-02 12:26:20 UTC  CROP  P02 P02_c01.jpg scan_box=1242,188,1459,239 size=700x165
2026-12-02 12:26:20 UTC  CROP  P03 P03_c01.jpg scan_box=254,239,477,304 size=700x204
2026-12-02 12:26:20 UTC  CROP  P05 P05_c01.jpg scan_box=1238,263,1336,308 size=700x321
2026-12-02 12:26:20 UTC  CROP  P06 P06_c01.jpg scan_box=558,323,621,367 size=700x489
2026-12-02 12:26:20 UTC  CROP  P08 P08_c01.jpg scan_box=1108,398,1334,440 size=700x130
2026-12-02 12:26:21 UTC  CROP  P10 P10_c01.jpg scan_box=714,463,779,511 size=700x517
2026-12-02 12:26:21 UTC  CROP  P14 P14_c01.jpg scan_box=1030,589,1255,641 size=700x162
2026-12-02 12:26:21 UTC  CROP  P17 P17_c01.jpg scan_box=286,731,447,779 size=700x209
2026-12-02 12:26:21 UTC  CROP  P19 P19_c01.jpg scan_box=1523,859,1702,919 size=700x235
2026-12-02 12:26:21 UTC  CROP  P20 P20_c01.jpg scan_box=986,941,1135,984 size=700x202
2026-12-02 12:26:22 UTC  CROP  P21 P21_c01.jpg scan_box=773,1071,845,1118 size=700x457
2026-12-02 12:26:22 UTC  CROP  P22 P22_c01.jpg scan_box=1100,1067,1321,1117 size=700x158
2026-12-02 12:26:22 UTC  CROP  P23 P23_c01.jpg scan_box=1169,1142,1233,1192 size=700x547
2026-12-02 12:26:22 UTC  CROP  P24 P24_c01.jpg scan_box=863,1217,1003,1270 size=700x265
2026-12-02 12:26:23 UTC  CROP  P25 P25_c01.jpg scan_box=544,1288,684,1331 size=700x215
2026-12-02 12:26:23 UTC  CROP  P26 P26_c01.jpg scan_box=876,1289,1019,1338 size=700x240
2026-12-02 12:26:23 UTC  CROP  P29 P29_c01.jpg scan_box=1337,1410,1488,1463 size=700x246
2026-12-02 12:26:23 UTC  CROP  P30 P30_c01.jpg scan_box=332,1480,813,1539 size=700x86
2026-12-02 12:26:23 UTC  CROP  P30 P30_c02.jpg scan_box=749,1476,1139,1541 size=700x117
2026-12-02 12:26:24 UTC  CROP  P37 P37_c01.jpg scan_box=351,1756,669,1819 size=700x139
2026-12-02 12:26:24 UTC  CROP  P40 P40_c01.jpg scan_box=685,1831,833,1878 size=700x222
2026-12-02 12:26:24 UTC  CROP  P45 P45_c01.jpg scan_box=1350,1888,1498,1941 size=700x251
2026-12-02 12:26:24 UTC  CROP  P46 P46_c01.jpg scan_box=472,1967,641,2017 size=700x207
2026-12-02 12:26:25 UTC  CROP  P47 P47_c01.jpg scan_box=464,2020,650,2093 size=700x275
2026-12-02 12:26:25 UTC  CROP  P49 P49_c01.jpg scan_box=1214,2032,1427,2089 size=700x187
2026-12-02 12:26:25 UTC  CROP  P51 P51_c01.jpg scan_box=495,2103,633,2158 size=700x279
2026-12-02 12:27:43 UTC  READINGS  places=25 letters=49 seen_sha256=e3e4c5da0d0f5fc2d626921a775e983f5754f345039b10128d385f5ec7f9a858
2026-12-02 12:30:33 UTC  APPLY  places=25 changed=6 page_sha256=6623ef5b613a9eec7785947a7becacad24d65cfdb00ac34b537a17f7f441ecb1 answers_sha256=c2d447e207a8d1c16c64fa39e4845c76e3d3fcc013fbb36c29beadba8d237e12 unknown_commands=0
2026-12-02 12:30:33 UTC  DONE  all conditions hold
2026-12-02 12:54:47 UTC  APPLY  places=25 changed=7 page_sha256=385a57d26b83d0329f8afd9e13ef9bc18c4c4ee806c236098b7e95de18c875f2 answers_sha256=90c5c4ce6ed7b8229112d40011fe6501decf669ae6745d85cfe3e520055f96eb unknown_commands=0
2026-12-02 12:54:47 UTC  DONE  all conditions hold
2026-12-02 12:56:17 UTC  DONE  all conditions hold
```
