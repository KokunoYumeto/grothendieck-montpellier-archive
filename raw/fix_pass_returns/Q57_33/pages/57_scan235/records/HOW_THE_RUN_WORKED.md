# How the run worked: Q57_33_57_235

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_33_57_235

Page: cote 57, scan 235. Written by tools/done.py from out/progress.log, 2026-12-03 12:04:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 8 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 11 |
| low | 5 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:58:32 UTC  PLACES  places=20 pictures=5 his=0 placed_by_map=28
2026-12-03 11:59:53 UTC  CROP  P01 P01_c01.jpg scan_box=562,72,946,160 size=700x160
2026-12-03 11:59:53 UTC  CROP  P03 P03_c01.jpg scan_box=1097,84,1202,151 size=700x447
2026-12-03 11:59:54 UTC  CROP  P06 P06_c01.jpg scan_box=1381,295,1641,377 size=700x221
2026-12-03 11:59:54 UTC  CROP  P10 P10_c01.jpg scan_box=353,670,436,733 size=700x531
2026-12-03 11:59:54 UTC  CROP  P12 P12_c01.jpg scan_box=627,764,718,822 size=700x446
2026-12-03 11:59:54 UTC  CROP  P13 P13_c01.jpg scan_box=997,774,1467,837 size=700x94
2026-12-03 11:59:54 UTC  CROP  P14 P14_c01.jpg scan_box=997,848,1247,1020 size=700x482
2026-12-03 11:59:54 UTC  CROP  P14 P14_c02.jpg scan_box=477,867,771,926 size=700x140
2026-12-03 11:59:54 UTC  CROP  P15 P15_c01.jpg scan_box=513,973,684,1060 size=700x356
2026-12-03 11:59:55 UTC  CROP  P16 P16_c01.jpg scan_box=351,1112,626,1183 size=700x181
2026-12-03 11:59:55 UTC  CROP  P17 P17_c01.jpg scan_box=959,1110,1083,1179 size=700x390
2026-12-03 11:59:55 UTC  CROP  P18 P18_c01.jpg scan_box=904,1324,987,1378 size=700x455
2026-12-03 11:59:55 UTC  CROP  P20 P20_c01.jpg scan_box=1031,1465,1337,1584 size=700x272
2026-12-03 11:59:55 UTC  CROP  P21 P21_c01.jpg scan_box=1244,1601,1413,1700 size=700x410
2026-12-03 11:59:55 UTC  CROP  P22 P22_c01.jpg scan_box=606,1765,793,1824 size=700x221
2026-12-03 11:59:56 UTC  CROP  P22 P22_c02.jpg scan_box=468,1769,631,1848 size=700x339
2026-12-03 11:59:56 UTC  CROP  P23 P23_c01.jpg scan_box=473,1804,537,1857 size=700x580
2026-12-03 11:59:56 UTC  CROP  P24 P24_c01.jpg scan_box=887,1825,962,1887 size=700x579
2026-12-03 11:59:56 UTC  CROP  P25 P25_c01.jpg scan_box=678,1907,973,1970 size=700x149
2026-12-03 11:59:56 UTC  CROP  P26 P26_c01.jpg scan_box=343,1908,655,2025 size=700x262
2026-12-03 11:59:56 UTC  CROP  P27 P27_c01.jpg scan_box=1035,2041,1179,2090 size=700x238
2026-12-03 11:59:56 UTC  CROP  P28 P28_c01.jpg scan_box=941,2081,1164,2131 size=700x157
2026-12-03 11:59:57 UTC  CROP  P28 P28_c02.jpg scan_box=478,2083,843,2131 size=700x92
2026-12-03 12:00:40 UTC  READINGS  places=20 letters=37 seen_sha256=005fcf9d4687fb13d6cf8088e4ded1f6afef6d41fc1d7660af49befcdcec930a
2026-12-03 12:02:23 UTC  CROP  P26 P26_c02.jpg scan_box=561,1920,656,1977 size=700x420
2026-12-03 12:04:52 UTC  APPLY  places=20 changed=12 page_sha256=0ab51926fbdd38944fbda1ca9031f267d606b34ac658e515d15ee1d626f22ab3 answers_sha256=30128ab97976d545af489296b3a3d8814446dc0d71bb09019590fc2dbf1b38f4 unknown_commands=0
2026-12-03 12:04:52 UTC  DONE  all conditions hold
```
