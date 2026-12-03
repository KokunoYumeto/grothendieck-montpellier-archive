# How the run worked: Q157x5_46_157-5_232

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_46_157-5_232

Page: cote 157-5, scan 232. Written by tools/done.py from out/progress.log, 2026-12-03 15:35:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| mine | 12 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:06:01 UTC  PLACES  places=15 pictures=2 his=0 placed_by_map=21
2026-12-03 15:07:18 UTC  CROP  P03 P03_c01.jpg scan_box=439,192,731,278 size=700x206
2026-12-03 15:07:19 UTC  CROP  P04 P04_c01.jpg scan_box=374,281,529,375 size=700x425
2026-12-03 15:07:19 UTC  CROP  P06 P06_c01.jpg scan_box=1256,223,1646,309 size=700x154
2026-12-03 15:07:20 UTC  CROP  P07 P07_c01.jpg scan_box=1464,491,1634,565 size=700x305
2026-12-03 15:07:20 UTC  CROP  P08 P08_c01.jpg scan_box=423,687,517,745 size=700x432
2026-12-03 15:07:21 UTC  CROP  P09 P09_c01.jpg scan_box=711,655,803,734 size=700x601
2026-12-03 15:07:21 UTC  CROP  P11 P11_c01.jpg scan_box=1535,879,1666,972 size=700x497
2026-12-03 15:07:22 UTC  CROP  P12 P12_c01.jpg scan_box=622,1138,897,1238 size=700x255
2026-12-03 15:07:22 UTC  CROP  P13 P13_c01.jpg scan_box=1480,1046,1674,1158 size=700x404
2026-12-03 15:07:23 UTC  CROP  P14 P14_c01.jpg scan_box=632,1200,834,1309 size=700x378
2026-12-03 15:07:23 UTC  CROP  P15 P15_c01.jpg scan_box=657,1475,867,1561 size=700x287
2026-12-03 15:07:23 UTC  CROP  P16 P16_c01.jpg scan_box=287,1700,593,1841 size=700x323
2026-12-03 15:07:24 UTC  CROP  P17 P17_c01.jpg scan_box=1227,1600,1331,1702 size=700x687
2026-12-03 15:07:24 UTC  CROP  P18 P18_c01.jpg scan_box=1247,1465,1674,1681 size=700x354
2026-12-03 15:07:25 UTC  CROP  P20 P20_c01.jpg scan_box=918,1819,1141,1951 size=700x414
2026-12-03 15:09:30 UTC  READINGS  places=15 letters=15 seen_sha256=2ce02a11cfe54a562c8594efdf5bc8b1cfca702b40804a7bf3cead2ce1a0ed03
2026-12-03 15:11:26 UTC  CROP  P09 P09_c02.jpg scan_box=540,1500,650,1602 size=700x649 on=G02
2026-12-03 15:12:18 UTC  APPLY  places=15 changed=13 page_sha256=eee71fe3e39f3cf794cca2c097741f95e069c669d93aeacc83d9d41ebc686f54 answers_sha256=80ff091814ceb42e34f94f69bcac64e946581f49196c7db9187112c682bda6d9 unknown_commands=0
2026-12-03 15:12:18 UTC  DONE  all conditions hold
2026-12-03 15:32:42 UTC  DONE  all conditions hold
2026-12-03 15:35:32 UTC  DONE  all conditions hold
```
