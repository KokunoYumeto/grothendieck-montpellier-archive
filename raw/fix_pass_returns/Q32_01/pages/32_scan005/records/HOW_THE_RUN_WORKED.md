# How the run worked: Q32_01_32_005

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q32_01_32_005

Page: cote 32, scan 5. Written by tools/done.py from out/progress.log, 2026-12-03 15:34:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 1 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 9 |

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
| kept, on a close-up | 9 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:27:11 UTC  PLACES  places=19 pictures=4 his=1 placed_by_map=20
2026-12-03 15:28:54 UTC  CROP  P01 P01_c01.jpg scan_box=797,57,910,135 size=700x483
2026-12-03 15:28:55 UTC  CROP  P02 P02_c01.jpg scan_box=1007,134,1231,201 size=700x209
2026-12-03 15:28:55 UTC  CROP  P03 P03_c01.jpg scan_box=1031,176,1251,258 size=700x261
2026-12-03 15:28:55 UTC  CROP  P04 P04_c01.jpg scan_box=1527,184,1651,279 size=700x536
2026-12-03 15:28:56 UTC  CROP  P05 P05_c01.jpg scan_box=1174,334,1315,398 size=700x318
2026-12-03 15:28:57 UTC  CROP  P06 P06_c01.jpg scan_box=1141,401,1266,462 size=700x342
2026-12-03 15:28:57 UTC  CROP  P07 P07_c01.jpg scan_box=1318,389,1436,470 size=700x481
2026-12-03 15:28:57 UTC  CROP  P08 P08_c01.jpg scan_box=802,472,957,563 size=700x411
2026-12-03 15:28:58 UTC  CROP  P08 P08_c02.jpg scan_box=956,478,1051,569 size=700x671
2026-12-03 15:28:58 UTC  CROP  P12 P12_c01.jpg scan_box=1168,704,1239,771 size=700x661
2026-12-03 15:28:58 UTC  CROP  P12 P12_c02.jpg scan_box=1139,772,1216,844 size=700x655
2026-12-03 15:28:59 UTC  CROP  P14 P14_c01.jpg scan_box=836,1234,961,1308 size=700x414
2026-12-03 15:28:59 UTC  CROP  P15 P15_c01.jpg scan_box=1067,1226,1194,1303 size=700x424
2026-12-03 15:28:59 UTC  CROP  P16 P16_c01.jpg scan_box=320,1332,401,1412 size=700x691
2026-12-03 15:29:00 UTC  CROP  P17 P17_c01.jpg scan_box=610,1514,855,1621 size=700x306
2026-12-03 15:29:00 UTC  CROP  P18 P18_c01.jpg scan_box=1473,1492,1651,1565 size=700x287 on=G04
2026-12-03 15:29:00 UTC  CROP  P22 P22_c01.jpg scan_box=197,49,627,186 size=700x223
2026-12-03 15:29:01 UTC  CROP  P22 P22_c02.jpg scan_box=726,604,859,802 size=470x700
2026-12-03 15:30:23 UTC  CROP  P08 P08_c03.jpg scan_box=1124,501,1257,568 size=700x353
2026-12-03 15:30:24 UTC  CROP  P11 P11_c01.jpg scan_box=1416,640,1517,693 size=700x367
2026-12-03 15:30:24 UTC  CROP  P16 P16_c02.jpg scan_box=1112,1390,1306,1490 size=700x361
2026-12-03 15:31:05 UTC  READINGS  places=19 letters=36 seen_sha256=86c310a76b688ae6f332586f039d5e76a3114bea570881598865f15f1786410b
2026-12-03 15:32:44 UTC  CROP  P01 P01_c02.jpg scan_box=529,53,593,154 size=444x700
2026-12-03 15:32:44 UTC  CROP  P03 P03_c02.jpg scan_box=1096,177,1218,250 size=700x419
2026-12-03 15:32:45 UTC  CROP  X01 X01_c01.jpg scan_box=1437,948,1585,1070 size=700x577 on=G03
2026-12-03 15:34:39 UTC  APPLY  places=19 changed=8 page_sha256=571d1f90f422fe7e31457239bcecd7a6cb86a049768f8014647828dad18962e0 answers_sha256=9a93251cac12457a954e3e894d11a9f399c3f3a58a2fd7d7605dae9d85461e76 unknown_commands=0
2026-12-03 15:34:39 UTC  DONE  all conditions hold
```
