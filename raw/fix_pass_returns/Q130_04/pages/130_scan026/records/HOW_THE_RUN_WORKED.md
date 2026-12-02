# How the run worked: Q130_04_130_026

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q130_04_130_026

Page: cote 130, scan 26. Written by tools/done.py from out/progress.log, 2026-12-02 12:55:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 5 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| PLAIN | 2 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 9 |
| low | 4 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:24:45 UTC  PLACES  places=17 pictures=4 his=0 placed_by_map=17
2026-12-02 12:26:59 UTC  CROP  P01 P01_c01.jpg scan_box=797,43,1109,178 size=700x303
2026-12-02 12:26:59 UTC  CROP  P01 P01_c02.jpg scan_box=366,181,630,300 size=700x316
2026-12-02 12:27:00 UTC  CROP  P02 P02_c01.jpg scan_box=1399,122,1851,224 size=700x158
2026-12-02 12:27:00 UTC  CROP  P02 P02_c02.jpg scan_box=1480,37,2069,154 size=700x139
2026-12-02 12:27:00 UTC  CROP  P03 P03_c01.jpg scan_box=1008,271,1252,373 size=700x293 on=G02
2026-12-02 12:27:00 UTC  CROP  P04 P04_c01.jpg scan_box=1406,221,1598,800 size=232x700
2026-12-02 12:27:01 UTC  CROP  P05 P05_c01.jpg scan_box=1635,275,1712,371 size=561x700
2026-12-02 12:27:01 UTC  CROP  P06 P06_c01.jpg scan_box=1756,345,1930,426 size=700x326
2026-12-02 12:27:01 UTC  CROP  P07 P07_c01.jpg scan_box=468,604,821,711 size=700x212
2026-12-02 12:27:01 UTC  CROP  P09 P09_c01.jpg scan_box=1380,802,1481,883 size=700x561
2026-12-02 12:27:01 UTC  CROP  P11 P11_c01.jpg scan_box=1223,884,1401,953 size=700x271
2026-12-02 12:27:02 UTC  CROP  P12 P12_c01.jpg scan_box=1463,880,1570,946 size=700x432
2026-12-02 12:27:02 UTC  CROP  P13 P13_c01.jpg scan_box=521,991,831,1073 size=700x185
2026-12-02 12:27:02 UTC  CROP  P14 P14_c01.jpg scan_box=1314,1076,1446,1149 size=700x387
2026-12-02 12:27:02 UTC  CROP  P15 P15_c01.jpg scan_box=1456,1070,1555,1144 size=700x523
2026-12-02 12:27:02 UTC  CROP  P15 P15_c02.jpg scan_box=516,1153,683,1229 size=700x319
2026-12-02 12:27:03 UTC  CROP  P17 P17_c01.jpg scan_box=663,1224,958,1291 size=700x159
2026-12-02 12:27:03 UTC  CROP  P18 P18_c01.jpg scan_box=1377,1284,1638,1348 size=700x172
2026-12-02 12:27:03 UTC  CROP  P19 P19_c01.jpg scan_box=1469,1360,1581,1413 size=700x331
2026-12-02 12:27:03 UTC  CROP  P20 P20_c01.jpg scan_box=469,1358,789,1649 size=700x637 on=page.jpg
2026-12-02 12:29:15 UTC  READINGS  places=17 letters=32 seen_sha256=0ebb1ab8473b6a65c6880a803f67bdf7c06daa5cfb5f256a370f92c6f5d5d108
2026-12-02 12:31:13 UTC  CROP  P01 P01_c03.jpg scan_box=311,213,427,276 size=700x380
2026-12-02 12:31:14 UTC  CROP  P02 P02_c03.jpg scan_box=1825,96,2048,226 size=700x408
2026-12-02 12:31:14 UTC  CROP  P07 P07_c02.jpg scan_box=265,403,348,501 size=593x700
2026-12-02 12:33:58 UTC  APPLY  places=17 changed=9 page_sha256=0c5df6d0562adb092853da94534c7a48d2c36b62b7ebd1368da3a4fc63379a69 answers_sha256=c6cb03bda6a7edc542d20bfaf073d3e8801644c7132286732dcae740cb7b920d unknown_commands=0
2026-12-02 12:33:58 UTC  DONE  all conditions hold
2026-12-02 12:55:55 UTC  DONE  all conditions hold
```
