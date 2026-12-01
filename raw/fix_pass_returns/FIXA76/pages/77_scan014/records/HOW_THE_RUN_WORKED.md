# How the run worked: FIXA76_77_014

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA76_77_014

Page: cote 77, scan 14. Written by tools/done.py from out/progress.log, 2026-12-01 15:45:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 1 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| PLAIN | 3 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 14 |
| low | 4 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 10:59:01 UTC  PLACES  places=21 pictures=7 his=0 placed_by_map=0
2026-12-01 11:01:11 UTC  CROP  P01 P01_c01.jpg scan_box=59,7,893,123 size=700x97 on=page.jpg
2026-12-01 11:01:20 UTC  CROP  P01 P01_c02.jpg scan_box=646,7,1264,159 size=700x172 on=page.jpg
2026-12-01 11:01:27 UTC  CROP  P02 P02_c01.jpg scan_box=666,331,920,438 size=700x295
2026-12-01 11:01:34 UTC  CROP  P03 P03_c01.jpg scan_box=458,599,621,692 size=700x399
2026-12-01 11:01:42 UTC  CROP  P03 P03_c02.jpg scan_box=656,588,840,673 size=700x323
2026-12-01 11:01:54 UTC  CROP  P05 P05_c01.jpg scan_box=578,802,755,897 size=700x376
2026-12-01 11:01:59 UTC  CROP  P07 P07_c01.jpg scan_box=482,907,689,987 size=700x271
2026-12-01 11:02:09 UTC  CROP  P10 P10_c01.jpg scan_box=681,1118,764,1184 size=700x557
2026-12-01 11:02:16 UTC  CROP  P12 P12_c01.jpg scan_box=594,1278,945,1406 size=700x255 on=page.jpg
2026-12-01 11:02:29 UTC  CROP  P12 P12_c02.jpg scan_box=893,1258,1161,1390 size=700x345 on=page.jpg
2026-12-01 11:02:33 UTC  CROP  P12 P12_c03.jpg scan_box=1132,1258,1603,1386 size=700x190 on=page.jpg
2026-12-01 11:02:39 UTC  CROP  P14 P14_c01.jpg scan_box=610,1410,993,1665 size=700x466 on=page.jpg
2026-12-01 11:02:46 UTC  CROP  P15 P15_c01.jpg scan_box=350,1633,1021,1733 size=700x104 on=page.jpg
2026-12-01 11:02:53 UTC  CROP  P16 P16_c01.jpg scan_box=633,1886,727,1967 size=700x603
2026-12-01 11:03:11 UTC  CROP  P19 P19_c01.jpg scan_box=1318,1992,1503,2045 size=700x201
2026-12-01 11:03:22 UTC  CROP  P21 P21_c01.jpg scan_box=1524,2071,1612,2140 size=700x549
2026-12-01 11:03:58 UTC  CROP  P03 P03_c03.jpg scan_box=244,602,440,709 size=700x382
2026-12-01 11:03:59 UTC  CROP  P04 P04_c01.jpg scan_box=241,696,642,808 size=700x196
2026-12-01 11:03:59 UTC  CROP  P09 P09_c01.jpg scan_box=268,1014,401,1090 size=700x400
2026-12-01 11:03:59 UTC  CROP  P13 P13_c01.jpg scan_box=640,1379,851,1462 size=700x275
2026-12-01 11:03:59 UTC  CROP  P15 P15_c02.jpg scan_box=722,1732,1110,1812 size=700x144 on=G07
2026-12-01 11:04:00 UTC  CROP  P19 P19_c02.jpg scan_box=1317,1987,1508,2042 size=700x202
2026-12-01 11:04:00 UTC  CROP  P21 P21_c02.jpg scan_box=1524,2071,1612,2140 size=700x549
2026-12-01 11:06:10 UTC  READINGS  places=21 letters=40 seen_sha256=cd98ee7ccf73253be3140f97efcead8a8b730c112d7f56ddb1986403b49cd64b
2026-12-01 11:06:32 UTC  CROP  P01 P01_c03.jpg scan_box=466,23,690,139 size=700x362 on=page.jpg
2026-12-01 11:06:32 UTC  CROP  P01 P01_c04.jpg scan_box=941,15,1300,123 size=700x211 on=page.jpg
2026-12-01 11:06:33 UTC  CROP  P12 P12_c04.jpg scan_box=1264,1274,1472,1390 size=700x390 on=page.jpg
2026-12-01 11:06:33 UTC  CROP  P08 P08_c01.jpg scan_box=1235,929,1341,985 size=700x370
2026-12-01 11:06:33 UTC  CROP  P03 P03_c04.jpg scan_box=231,616,425,701 size=700x307
2026-12-01 11:07:19 UTC  APPLY  places=21 changed=7 page_sha256=0742c1fa437c3d4d188a5e55c3606327eeece32e67599bf1c743892cd1d88318 answers_sha256=c8a3c3ed2512c451fc94c9071b4cd0b596b9797e618536c57c16d7cb0320b267 unknown_commands=0
2026-12-01 11:07:52 UTC  DONE  all conditions hold
2026-12-01 15:45:02 UTC  DONE  all conditions hold
```
