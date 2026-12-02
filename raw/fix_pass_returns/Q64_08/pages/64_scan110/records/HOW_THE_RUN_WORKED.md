# How the run worked: Q64_08_64_110

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_08_64_110

Page: cote 64, scan 110. Written by tools/done.py from out/progress.log, 2026-12-02 13:41:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| PAGE | 3 |
| SENSE | 3 |
| SKELETON | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 9 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| changed, without a close-up | 1 |
| kept, on a close-up | 4 |

Changed without a close-up: P13 (none (G02 x1.00)).

## The log

```
2026-12-02 13:17:31 UTC  PLACES  places=15 pictures=8 his=0 placed_by_map=20
2026-12-02 13:20:18 UTC  CROP  P02 P02_c01.jpg scan_box=918,186,1062,257 size=700x345
2026-12-02 13:20:19 UTC  CROP  P04 P04_c01.jpg scan_box=1364,176,1545,289 size=700x437
2026-12-02 13:20:19 UTC  CROP  P06 P06_c01.jpg scan_box=197,456,299,558 size=700x700
2026-12-02 13:20:19 UTC  CROP  P07 P07_c01.jpg scan_box=672,456,901,533 size=700x235
2026-12-02 13:20:19 UTC  CROP  P08 P08_c01.jpg scan_box=1128,448,1204,523 size=700x691
2026-12-02 13:20:19 UTC  CROP  P09 P09_c01.jpg scan_box=1177,495,1480,565 size=700x162
2026-12-02 13:20:19 UTC  CROP  P12 P12_c01.jpg scan_box=527,760,818,859 size=700x238
2026-12-02 13:20:20 UTC  CROP  P14 P14_c01.jpg scan_box=1304,761,1665,885 size=700x240
2026-12-02 13:20:20 UTC  CROP  P15 P15_c01.jpg scan_box=264,1150,364,1218 size=700x476
2026-12-02 13:20:20 UTC  CROP  P16 P16_c01.jpg scan_box=617,1091,1153,1193 size=700x133
2026-12-02 13:20:20 UTC  CROP  P18 P18_c01.jpg scan_box=1093,1591,1368,1673 size=700x209
2026-12-02 13:20:20 UTC  CROP  P20 P20_c01.jpg scan_box=980,2170,1111,2265 size=700x508
2026-12-02 13:20:20 UTC  CROP  P21 P21_c01.jpg scan_box=65,860,275,1027 size=700x557
2026-12-02 13:20:21 UTC  CROP  P21 P21_c02.jpg scan_box=83,1024,215,1162 size=670x700
2026-12-02 13:20:21 UTC  CROP  P22 P22_c01.jpg scan_box=1331,1091,1660,1217 size=700x268
2026-12-02 13:20:21 UTC  CROP  P22 P22_c02.jpg scan_box=1324,1276,1676,1440 size=700x326 on=page.jpg
2026-12-02 13:20:21 UTC  CROP  P23 P23_c01.jpg scan_box=36,1472,440,1788 size=700x548
2026-12-02 13:22:24 UTC  READINGS  places=15 letters=28 seen_sha256=e7d65c6144cb0923488712d4b3d5052c77a6fb1560df9fe7ef4b6f1d280b736c
2026-12-02 13:24:29 UTC  CROP  P18 P18_c02.jpg scan_box=159,1579,842,1703 size=700x127 on=page.jpg
2026-12-02 13:25:45 UTC  CROP  X02 X02_c01.jpg scan_box=890,1686,1026,1764 size=700x401 on=G04
2026-12-02 13:25:45 UTC  CROP  X03 X03_c01.jpg scan_box=1400,1682,1557,1766 size=700x375 on=G04
2026-12-02 13:27:26 UTC  APPLY  places=15 changed=14 page_sha256=0396b87023e88472a970a956138cd21c92353a9cf7055374b2b9c02fb956a925 answers_sha256=e6afab33c0a42967267c784ad5c949cec3f9d2ac17e3584e308351a3608f9355 unknown_commands=0
2026-12-02 13:27:26 UTC  DONE  all conditions hold
2026-12-02 13:36:52 UTC  APPLY  places=15 changed=14 page_sha256=0396b87023e88472a970a956138cd21c92353a9cf7055374b2b9c02fb956a925 answers_sha256=7b9a42b2fc582a4f549f2cd18973b13794f6f7c231faa8eb1f51ffc9f187a4ab unknown_commands=0
2026-12-02 13:36:52 UTC  DONE  all conditions hold
2026-12-02 13:41:20 UTC  DONE  all conditions hold
```
