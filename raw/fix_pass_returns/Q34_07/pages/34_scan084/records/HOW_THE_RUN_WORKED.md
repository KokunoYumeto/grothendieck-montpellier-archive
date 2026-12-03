# How the run worked: Q34_07_34_084

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q34_07_34_084

Page: cote 34, scan 84. Written by tools/done.py from out/progress.log, 2026-12-03 15:03:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 14 |

| confidence | places |
|---|---|
| high | 16 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 20 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:57:05 UTC  PLACES  places=22 pictures=6 his=0 placed_by_map=34
2026-12-03 14:58:29 UTC  CROP  P01 P01_c01.jpg scan_box=355,44,600,125 size=700x231
2026-12-03 14:58:29 UTC  CROP  P02 P02_c01.jpg scan_box=616,44,936,138 size=700x206
2026-12-03 14:58:29 UTC  CROP  P03 P03_c01.jpg scan_box=1372,180,1646,276 size=700x245
2026-12-03 14:58:29 UTC  CROP  P03 P03_c02.jpg scan_box=266,283,567,360 size=700x179
2026-12-03 14:58:29 UTC  CROP  P04 P04_c01.jpg scan_box=1040,289,1546,373 size=700x116
2026-12-03 14:58:30 UTC  CROP  P05 P05_c01.jpg scan_box=392,471,692,557 size=700x201 on=G02
2026-12-03 14:58:30 UTC  CROP  P05 P05_c02.jpg scan_box=377,632,682,813 size=700x415 on=G03
2026-12-03 14:58:30 UTC  CROP  P06 P06_c01.jpg scan_box=1028,513,1170,584 size=700x350
2026-12-03 14:58:30 UTC  CROP  P08 P08_c01.jpg scan_box=924,654,1186,717 size=700x168
2026-12-03 14:58:30 UTC  CROP  P14 P14_c01.jpg scan_box=1496,1006,1651,1083 size=700x348
2026-12-03 14:58:31 UTC  CROP  P14 P14_c02.jpg scan_box=287,1097,479,1164 size=700x244
2026-12-03 14:58:31 UTC  CROP  P15 P15_c01.jpg scan_box=1007,1081,1471,1164 size=700x125
2026-12-03 14:58:31 UTC  CROP  P17 P17_c01.jpg scan_box=280,1330,517,1418 size=700x260
2026-12-03 14:58:31 UTC  CROP  P18 P18_c01.jpg scan_box=773,1323,862,1377 size=700x425
2026-12-03 14:59:12 UTC  CROP  P19 P19_c01.jpg scan_box=515,1481,923,1592 size=700x190
2026-12-03 14:59:12 UTC  CROP  P20 P20_c01.jpg scan_box=282,1586,394,1653 size=700x419
2026-12-03 14:59:12 UTC  CROP  P21 P21_c01.jpg scan_box=507,1665,941,1774 size=700x176
2026-12-03 14:59:12 UTC  CROP  P21 P21_c02.jpg scan_box=1164,1663,1473,1760 size=700x220
2026-12-03 14:59:13 UTC  CROP  P22 P22_c01.jpg scan_box=503,1774,857,1875 size=700x200
2026-12-03 14:59:13 UTC  CROP  P22 P22_c02.jpg scan_box=863,1772,1231,1863 size=700x173
2026-12-03 14:59:13 UTC  CROP  P24 P24_c01.jpg scan_box=572,1855,795,1966 size=700x348
2026-12-03 14:59:13 UTC  CROP  P26 P26_c01.jpg scan_box=292,1957,414,2059 size=700x585
2026-12-03 14:59:13 UTC  CROP  P27 P27_c01.jpg scan_box=575,1950,678,2020 size=700x476
2026-12-03 14:59:14 UTC  CROP  P31 P31_c01.jpg scan_box=1415,1961,1542,2020 size=700x325 on=G06
2026-12-03 14:59:14 UTC  CROP  P32 P32_c01.jpg scan_box=1506,1919,1656,2021 size=700x476
2026-12-03 14:59:14 UTC  CROP  P33 P33_c01.jpg scan_box=309,2016,437,2112 size=700x525
2026-12-03 14:59:14 UTC  CROP  P34 P34_c01.jpg scan_box=696,2023,1048,2106 size=700x165
2026-12-03 14:59:14 UTC  CROP  P34 P34_c02.jpg scan_box=1099,2027,1552,2111 size=700x130
2026-12-03 14:59:15 UTC  CROP  P03 P03_c03.jpg scan_box=1067,208,1375,275 size=700x152
2026-12-03 15:00:36 UTC  READINGS  places=22 letters=44 seen_sha256=7a4162fe6abaab0bad143b0cf16913d17633c1304c06801b42038b69f518eb73
2026-12-03 15:03:08 UTC  APPLY  places=22 changed=2 page_sha256=794a31347f7cda225708fcb5a7a2a77396e8fbf4edbbb6768022532855b74fd6 answers_sha256=edd21b9be0f64d831782c93b1c9056726838a42215fa1989c83da9124a0a1436 unknown_commands=0
2026-12-03 15:03:08 UTC  DONE  all conditions hold
```
