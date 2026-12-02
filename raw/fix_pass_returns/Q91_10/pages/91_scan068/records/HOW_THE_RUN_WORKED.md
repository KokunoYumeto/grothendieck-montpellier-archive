# How the run worked: Q91_10_91_068

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q91_10_91_068

Page: cote 91, scan 68. Written by tools/done.py from out/progress.log, 2026-12-02 12:50:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 9 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 8 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 16 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 23 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:24:22 UTC  PLACES  places=23 pictures=4 his=0 placed_by_map=28
2026-12-02 12:25:41 UTC  CROP  P01 P01_c01.jpg scan_box=748,151,1050,247 size=700x223
2026-12-02 12:25:41 UTC  CROP  P03 P03_c01.jpg scan_box=978,273,1128,339 size=700x308
2026-12-02 12:25:42 UTC  CROP  P04 P04_c01.jpg scan_box=314,442,765,533 size=700x141
2026-12-02 12:25:42 UTC  CROP  P05 P05_c01.jpg scan_box=1395,449,1589,523 size=700x267
2026-12-02 12:25:42 UTC  CROP  P07 P07_c01.jpg scan_box=850,946,1079,1014 size=700x208
2026-12-02 12:25:42 UTC  CROP  P08 P08_c01.jpg scan_box=1508,934,1630,1011 size=700x442
2026-12-02 12:25:43 UTC  CROP  P09 P09_c01.jpg scan_box=540,1048,623,1126 size=700x658
2026-12-02 12:25:43 UTC  CROP  P10 P10_c01.jpg scan_box=1621,1040,1708,1099 size=700x475
2026-12-02 12:25:43 UTC  CROP  P12 P12_c01.jpg scan_box=1335,1252,1508,1338 size=700x348
2026-12-02 12:25:43 UTC  CROP  P15 P15_c01.jpg scan_box=682,1618,992,1693 size=700x169
2026-12-02 12:25:44 UTC  CROP  P16 P16_c01.jpg scan_box=1043,1618,1163,1730 size=700x653
2026-12-02 12:25:44 UTC  CROP  P17 P17_c01.jpg scan_box=726,1732,812,1807 size=700x610
2026-12-02 12:25:44 UTC  CROP  P18 P18_c01.jpg scan_box=1574,1748,1643,1800 size=700x528
2026-12-02 12:25:44 UTC  CROP  P19 P19_c01.jpg scan_box=591,1827,672,1903 size=700x657
2026-12-02 12:25:45 UTC  CROP  P20 P20_c01.jpg scan_box=714,1826,836,1908 size=700x470
2026-12-02 12:25:45 UTC  CROP  P22 P22_c01.jpg scan_box=382,1949,530,2050 size=700x478
2026-12-02 12:25:45 UTC  CROP  P23 P23_c01.jpg scan_box=661,2027,1125,2143 size=700x175
2026-12-02 12:25:45 UTC  CROP  P24 P24_c01.jpg scan_box=1319,2046,1397,2114 size=700x610
2026-12-02 12:25:46 UTC  CROP  P25 P25_c01.jpg scan_box=519,2127,588,2172 size=700x457
2026-12-02 12:25:46 UTC  CROP  P26 P26_c01.jpg scan_box=1333,2110,1471,2172 size=700x314
2026-12-02 12:25:46 UTC  CROP  P27 P27_c01.jpg scan_box=500,2168,620,2217 size=700x286
2026-12-02 12:25:46 UTC  CROP  P28 P28_c01.jpg scan_box=714,2163,765,2208 size=700x618
2026-12-02 12:27:08 UTC  CROP  P22 P22_c02.jpg scan_box=383,1952,531,2066 size=700x539
2026-12-02 12:27:09 UTC  CROP  P11 P11_c01.jpg scan_box=743,1245,1109,1330 size=700x163
2026-12-02 12:27:09 UTC  CROP  P28 P28_c02.jpg scan_box=732,2152,859,2217 size=700x358
2026-12-02 12:28:04 UTC  READINGS  places=23 letters=44 seen_sha256=3a73f72c49277b2af23eaa9dc78bfe4fb11e45c4576933447a4aba0ff8cd6b94
2026-12-02 12:29:55 UTC  CROP  X01 X01_c01.jpg scan_box=845,275,944,347 size=700x509 on=G01
2026-12-02 12:29:56 UTC  CROP  X02 X02_c01.jpg scan_box=1384,556,1562,636 size=700x315 on=G01
2026-12-02 12:29:56 UTC  CROP  X03 X03_c01.jpg scan_box=332,701,456,793 size=700x519 on=G01
2026-12-02 12:29:56 UTC  CROP  X04 X04_c01.jpg scan_box=565,1146,769,1243 size=700x333 on=G02
2026-12-02 12:29:56 UTC  CROP  X05 X05_c01.jpg scan_box=374,1389,494,1471 size=700x478 on=G02
2026-12-02 12:29:56 UTC  CROP  X06 X06_c01.jpg scan_box=746,1469,897,1562 size=700x431 on=G03
2026-12-02 12:29:57 UTC  CROP  X07 X07_c01.jpg scan_box=1570,1595,1656,1668 size=700x594 on=G03
2026-12-02 12:29:57 UTC  CROP  X08 X08_c01.jpg scan_box=1402,1827,1519,1903 size=700x455 on=G03
2026-12-02 12:29:57 UTC  CROP  X09 X09_c01.jpg scan_box=1329,2097,1472,2166 size=700x338 on=G04
2026-12-02 12:32:01 UTC  APPLY-STOPPED  out/extra.tsv, row 1: that stretch lies inside a place of out/places.tsv; decide it in its row there.
2026-12-02 12:32:27 UTC  APPLY  places=23 changed=23 page_sha256=0a506f7e5d135a40854f95d92b132c71a2d2e8379ea05996d2d8119a79cdcfc2 answers_sha256=1ab86be8aca862989771041feb09b005fb608c29ef3595939e78e48f5dd894b6 unknown_commands=0
2026-12-02 12:32:27 UTC  DONE  all conditions hold
2026-12-02 12:50:02 UTC  DONE  all conditions hold
```
