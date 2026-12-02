# How the run worked: Q126_01_126_005

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q126_01_126_005

Page: cote 126, scan 5. Written by tools/done.py from out/progress.log, 2026-12-02 09:50:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 4 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 10 |
| PAGE | 5 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 12 |
| low | 1 |
| medium | 9 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 16 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:34:48 UTC  PLACES  places=22 pictures=4 his=0 placed_by_map=28
2026-12-02 09:36:28 UTC  CROP  P02 P02_c01.jpg scan_box=389,215,1009,285 size=700x79
2026-12-02 09:36:29 UTC  CROP  P04 P04_c01.jpg scan_box=733,274,851,375 size=700x599
2026-12-02 09:36:29 UTC  CROP  P05 P05_c01.jpg scan_box=394,402,777,507 size=700x192
2026-12-02 09:36:29 UTC  CROP  P06 P06_c01.jpg scan_box=423,526,910,633 size=700x154 on=G02
2026-12-02 09:36:29 UTC  CROP  P07 P07_c01.jpg scan_box=1193,452,1672,613 size=700x235 on=G01
2026-12-02 09:36:29 UTC  CROP  P08 P08_c01.jpg scan_box=1289,639,1424,732 size=700x482
2026-12-02 09:36:30 UTC  CROP  P09 P09_c01.jpg scan_box=452,736,860,813 size=700x132
2026-12-02 09:36:30 UTC  CROP  P09 P09_c02.jpg scan_box=866,726,1242,789 size=700x117
2026-12-02 09:36:30 UTC  CROP  P10 P10_c01.jpg scan_box=383,932,753,1020 size=700x166
2026-12-02 09:36:30 UTC  CROP  P11 P11_c01.jpg scan_box=1167,796,1278,896 size=700x631
2026-12-02 09:36:30 UTC  CROP  P12 P12_c01.jpg scan_box=1051,908,1389,1002 size=700x195
2026-12-02 09:36:31 UTC  CROP  P14 P14_c01.jpg scan_box=1112,1050,1215,1145 size=700x646
2026-12-02 09:36:31 UTC  CROP  P16 P16_c01.jpg scan_box=858,1304,1005,1405 size=700x481
2026-12-02 09:36:31 UTC  CROP  P16 P16_c02.jpg scan_box=1022,1300,1158,1399 size=700x510
2026-12-02 09:36:31 UTC  CROP  P17 P17_c01.jpg scan_box=1403,1281,1541,1378 size=700x492
2026-12-02 09:36:31 UTC  CROP  P18 P18_c01.jpg scan_box=873,1430,1034,1487 size=700x248
2026-12-02 09:36:32 UTC  CROP  P19 P19_c01.jpg scan_box=1401,1379,1614,1464 size=700x279
2026-12-02 09:36:32 UTC  CROP  P20 P20_c01.jpg scan_box=692,1530,967,1601 size=700x181
2026-12-02 09:36:32 UTC  CROP  P21 P21_c01.jpg scan_box=933,1440,1410,1528 size=700x129
2026-12-02 09:36:32 UTC  CROP  P22 P22_c01.jpg scan_box=800,1638,911,1726 size=700x555
2026-12-02 09:36:33 UTC  CROP  P23 P23_c01.jpg scan_box=1116,1620,1308,1703 size=700x303
2026-12-02 09:36:33 UTC  CROP  P24 P24_c01.jpg scan_box=1354,1574,1648,1688 size=700x271
2026-12-02 09:36:33 UTC  CROP  P25 P25_c01.jpg scan_box=599,1780,738,1872 size=700x463
2026-12-02 09:36:33 UTC  CROP  P26 P26_c01.jpg scan_box=476,1983,660,2102 size=700x453
2026-12-02 09:38:20 UTC  READINGS  places=22 letters=43 seen_sha256=c38317b04621efd7d2c239b000de95072d9247502d97fa95be8a29668c36dc34
2026-12-02 09:41:42 UTC  APPLY  places=22 changed=6 page_sha256=7e1660b012112931253e55023501d15edfd4ed0752f5436307e0da54f930a2e3 answers_sha256=6a4fc62773f15242b6811c27cbde509215f47e55bdc78c05f7314315806dc28c unknown_commands=0
2026-12-02 09:41:42 UTC  DONE  all conditions hold
2026-12-02 09:50:19 UTC  DONE  all conditions hold
```
