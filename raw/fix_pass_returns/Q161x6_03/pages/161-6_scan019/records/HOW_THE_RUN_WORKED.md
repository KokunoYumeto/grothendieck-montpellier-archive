# How the run worked: Q161x6_03_161-6_019

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x6_03_161-6_019

Page: cote 161-6, scan 19. Written by tools/done.py from out/progress.log, 2026-12-02 09:48:37 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 28 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 34 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

28 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 5 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 12 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 17 |
| low | 2 |
| medium | 9 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 16 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:34:53 UTC  PLACES  places=28 pictures=4 his=0 placed_by_map=14
2026-12-02 09:36:10 UTC  CROP  P01 P01_c01.jpg scan_box=69,207,163,606 size=165x700 on=G01
2026-12-02 09:36:10 UTC  CROP  P02 P02_c01.jpg scan_box=321,57,402,280 size=254x700 on=G01
2026-12-02 09:36:11 UTC  CROP  P03 P03_c01.jpg scan_box=319,45,398,165 size=461x700 on=G01
2026-12-02 09:36:11 UTC  CROP  P04 P04_c01.jpg scan_box=377,497,448,732 size=211x700 on=G01
2026-12-02 09:36:11 UTC  CROP  P05 P05_c01.jpg scan_box=423,689,495,812 size=410x700 on=G02
2026-12-02 09:36:11 UTC  CROP  P06 P06_c01.jpg scan_box=416,375,528,699 size=242x700 on=G01
2026-12-02 09:36:11 UTC  CROP  P07 P07_c01.jpg scan_box=476,812,549,1034 size=230x700 on=G02
2026-12-02 09:36:13 UTC  CROP  P11 P11_c01.jpg scan_box=819,207,941,305 size=700x562 on=G01
2026-12-02 09:36:13 UTC  CROP  P12 P12_c01.jpg scan_box=934,199,1033,294 size=700x672 on=G01
2026-12-02 09:36:14 UTC  CROP  P13 P13_c01.jpg scan_box=1034,258,1123,331 size=700x574 on=G01
2026-12-02 09:36:14 UTC  CROP  P14 P14_c01.jpg scan_box=1123,365,1218,467 size=652x700 on=G01
2026-12-02 09:36:14 UTC  CROP  P15 P15_c01.jpg scan_box=1093,521,1202,592 size=700x456 on=G01
2026-12-02 09:36:14 UTC  CROP  P16 P16_c01.jpg scan_box=1021,606,1123,697 size=700x625 on=G01
2026-12-02 09:36:14 UTC  CROP  P17 P17_c01.jpg scan_box=909,642,1017,731 size=700x577 on=G01
2026-12-02 09:36:14 UTC  CROP  P18 P18_c01.jpg scan_box=766,593,862,688 size=700x693 on=G01
2026-12-02 09:36:15 UTC  CROP  P19 P19_c01.jpg scan_box=697,457,795,549 size=700x657 on=G01
2026-12-02 09:36:15 UTC  CROP  P20 P20_c01.jpg scan_box=697,292,798,396 size=680x700 on=G01
2026-12-02 09:36:15 UTC  CROP  P21 P21_c01.jpg scan_box=909,397,1027,520 size=672x700 on=G01
2026-12-02 09:36:15 UTC  CROP  P22 P22_c01.jpg scan_box=769,704,1013,813 size=700x313 on=M01
2026-12-02 09:36:15 UTC  CROP  P23 P23_c01.jpg scan_box=1303,243,1492,337 size=700x348 on=G01
2026-12-02 09:36:15 UTC  CROP  P24 P24_c01.jpg scan_box=1331,339,1473,502 size=610x700 on=G01
2026-12-02 09:36:16 UTC  CROP  P25 P25_c01.jpg scan_box=1237,537,1430,692 size=700x562 on=G01
2026-12-02 09:36:16 UTC  CROP  P26 P26_c01.jpg scan_box=1431,467,1711,655 size=700x470 on=G01
2026-12-02 09:36:16 UTC  CROP  P27 P27_c01.jpg scan_box=997,708,1221,828 size=700x375 on=G02
2026-12-02 09:36:16 UTC  CROP  P28 P28_c01.jpg scan_box=1011,710,1225,838 size=700x419 on=G02
2026-12-02 09:36:16 UTC  CROP  P29 P29_c01.jpg scan_box=582,831,1059,1111 size=700x411 on=G03
2026-12-02 09:36:17 UTC  CROP  P29 P29_c02.jpg scan_box=1035,833,1313,1112 size=697x700 on=G03
2026-12-02 09:36:17 UTC  CROP  P31 P31_c01.jpg scan_box=1147,54,1705,265 size=700x265 on=G01
2026-12-02 09:36:17 UTC  CROP  P32 P32_c01.jpg scan_box=1259,935,1680,1118 size=700x304 on=G02
2026-12-02 09:37:31 UTC  CROP  P04 P04_c02.jpg scan_box=349,527,442,674 size=443x700 on=G01
2026-12-02 09:37:32 UTC  CROP  X01 X01_c01.jpg scan_box=154,207,217,495 size=153x700 on=G01
2026-12-02 09:37:33 UTC  CROP  P23 P23_c02.jpg scan_box=1291,259,1367,380 size=440x700 on=G01
2026-12-02 09:37:33 UTC  CROP  P32 P32_c02.jpg scan_box=1267,550,1717,881 size=700x515 on=page.jpg
2026-12-02 09:37:33 UTC  CROP  P29 P29_c03.jpg scan_box=1018,1029,1290,1118 size=700x229 on=G03
2026-12-02 09:38:38 UTC  READINGS  places=28 letters=53 seen_sha256=c6ea7234f8ade54c3f1466f5c6ab612b7815f2f80a3c4d70afb1186e2e10e129
2026-12-02 09:40:26 UTC  CROP  P32 P32_c03.jpg scan_box=1499,770,1679,853 size=700x323 on=G02
2026-12-02 09:43:15 UTC  APPLY  places=28 changed=12 page_sha256=49ac8ba6f85a825b20281456321b86e95a7b3468df068c05e8e7d1b34a092aeb answers_sha256=401c5cd4ee3962f157fb54fde5b73af186e7927af8ccd7f88d87c6552fd5a08b unknown_commands=0
2026-12-02 09:43:16 UTC  DONE  all conditions hold
2026-12-02 09:47:27 UTC  APPLY  places=28 changed=12 page_sha256=49ac8ba6f85a825b20281456321b86e95a7b3468df068c05e8e7d1b34a092aeb answers_sha256=e15dec2c5d9adebed0cd8c4398ef75b6ff75ec02a652a34cf8382c567fffee34 unknown_commands=0
2026-12-02 09:47:27 UTC  DONE  all conditions hold
2026-12-02 09:48:37 UTC  DONE  all conditions hold
```
