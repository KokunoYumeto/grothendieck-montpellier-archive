# How the run worked: Q45_09_45_070

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q45_09_45_070

Page: cote 45, scan 70. Written by tools/done.py from out/progress.log, 2026-12-03 16:02:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 6 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 11 |
| low | 3 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 9 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:44:36 UTC  PLACES  places=20 pictures=5 his=0 placed_by_map=22
2026-12-03 15:46:25 UTC  CROP  P02 P02_c01.jpg scan_box=1205,200,1493,280 size=700x194
2026-12-03 15:46:26 UTC  CROP  P03 P03_c01.jpg scan_box=640,224,896,323 size=700x271
2026-12-03 15:46:26 UTC  CROP  P04 P04_c01.jpg scan_box=1366,244,1661,367 size=700x292 on=page.jpg
2026-12-03 15:46:26 UTC  CROP  P04 P04_c02.jpg scan_box=616,401,961,485 size=700x170
2026-12-03 15:46:27 UTC  CROP  P04 P04_c03.jpg scan_box=1189,406,1450,509 size=700x276
2026-12-03 15:46:27 UTC  CROP  P05 P05_c01.jpg scan_box=308,532,483,631 size=700x396
2026-12-03 15:46:27 UTC  CROP  P06 P06_c01.jpg scan_box=922,553,1035,631 size=700x483
2026-12-03 15:46:28 UTC  CROP  P07 P07_c01.jpg scan_box=1151,555,1335,640 size=700x323
2026-12-03 15:46:28 UTC  CROP  P08 P08_c01.jpg scan_box=1135,658,1345,736 size=700x260
2026-12-03 15:46:28 UTC  CROP  P09 P09_c01.jpg scan_box=204,859,499,992 size=700x316
2026-12-03 15:46:28 UTC  CROP  P09 P09_c02.jpg scan_box=587,862,734,940 size=700x371
2026-12-03 15:46:29 UTC  CROP  P11 P11_c01.jpg scan_box=636,1064,867,1127 size=700x191
2026-12-03 15:48:02 UTC  CROP  P12 P12_c01.jpg scan_box=1093,1064,1232,1125 size=700x307
2026-12-03 15:48:02 UTC  CROP  P12 P12_c02.jpg scan_box=1311,1063,1527,1124 size=700x198
2026-12-03 15:48:02 UTC  CROP  P13 P13_c01.jpg scan_box=805,1115,991,1158 size=700x162
2026-12-03 15:48:02 UTC  CROP  P14 P14_c01.jpg scan_box=1098,1131,1422,1210 size=700x171
2026-12-03 15:48:03 UTC  CROP  P15 P15_c01.jpg scan_box=729,1221,830,1266 size=700x312
2026-12-03 15:48:03 UTC  CROP  P17 P17_c01.jpg scan_box=1009,1262,1456,1338 size=700x119
2026-12-03 15:48:03 UTC  CROP  P18 P18_c01.jpg scan_box=1487,1262,1622,1312 size=700x259 on=G03
2026-12-03 15:48:03 UTC  CROP  P18 P18_c02.jpg scan_box=569,1335,700,1394 size=700x315 on=G03
2026-12-03 15:48:03 UTC  CROP  P19 P19_c01.jpg scan_box=742,1329,853,1392 size=700x397 on=G03
2026-12-03 15:48:04 UTC  CROP  P19 P19_c02.jpg scan_box=993,1322,1340,1402 size=700x161 on=G03
2026-12-03 15:48:04 UTC  CROP  P20 P20_c01.jpg scan_box=285,1526,640,1676 size=700x296
2026-12-03 15:48:04 UTC  CROP  P21 P21_c01.jpg scan_box=671,1603,931,1699 size=700x258 on=G04
2026-12-03 15:48:04 UTC  CROP  P22 P22_c01.jpg scan_box=308,1770,419,1836 size=700x416
2026-12-03 15:51:06 UTC  READINGS  places=20 letters=38 seen_sha256=39ae5bc38c4003a8f9ea27c8cbcdbf8545ce9d0a00a79cc1a9949369b9504b53
2026-12-03 15:56:01 UTC  APPLY  places=20 changed=10 page_sha256=8eaefee36e4c8b032b348ede3fad2deb858ea3e845afe3c9317753c5ba22990c answers_sha256=c13a6c13a7f9e40934808cd4e1012a017a97ccdb8c6056aa6bbe65838c230190 unknown_commands=0
2026-12-03 15:56:02 UTC  DONE  all conditions hold
2026-12-03 15:57:50 UTC  DONE  all conditions hold
2026-12-03 16:02:01 UTC  DONE  all conditions hold
```
