# How the run worked: Q34_03_34_015

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q34_03_34_015

Page: cote 34, scan 15. Written by tools/done.py from out/progress.log, 2026-12-02 12:13:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 3 |
| SKELETON | 3 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 14 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:44:52 UTC  PLACES  places=19 pictures=5 his=0 placed_by_map=33
2026-12-02 11:46:20 UTC  CROP  P03 P03_c01.jpg scan_box=224,156,506,225 size=700x171
2026-12-02 11:46:21 UTC  CROP  P06 P06_c01.jpg scan_box=241,309,398,380 size=700x317
2026-12-02 11:46:21 UTC  CROP  P07 P07_c01.jpg scan_box=630,375,804,445 size=700x282
2026-12-02 11:46:22 UTC  CROP  P08 P08_c01.jpg scan_box=918,379,1127,458 size=700x265
2026-12-02 11:46:22 UTC  CROP  P14 P14_c01.jpg scan_box=762,567,976,629 size=700x203
2026-12-02 11:46:23 UTC  CROP  P16 P16_c01.jpg scan_box=343,669,421,731 size=700x556
2026-12-02 11:46:23 UTC  CROP  P17 P17_c01.jpg scan_box=568,667,679,722 size=700x347
2026-12-02 11:46:24 UTC  CROP  P18 P18_c01.jpg scan_box=1239,633,1417,716 size=700x326
2026-12-02 11:46:24 UTC  CROP  P19 P19_c01.jpg scan_box=1047,824,1250,902 size=700x269
2026-12-02 11:46:25 UTC  CROP  P20 P20_c01.jpg scan_box=1235,883,1410,951 size=700x272
2026-12-02 11:46:25 UTC  CROP  P21 P21_c01.jpg scan_box=428,1010,608,1070 size=700x233
2026-12-02 11:46:25 UTC  CROP  P22 P22_c01.jpg scan_box=1150,975,1311,1041 size=700x287
2026-12-02 11:46:26 UTC  CROP  P23 P23_c01.jpg scan_box=927,1062,1074,1114 size=700x248
2026-12-02 11:46:26 UTC  CROP  P24 P24_c01.jpg scan_box=592,1146,790,1208 size=700x219
2026-12-02 11:46:27 UTC  CROP  P25 P25_c01.jpg scan_box=1198,1123,1297,1199 size=700x537
2026-12-02 11:46:27 UTC  CROP  P28 P28_c01.jpg scan_box=254,1393,433,1457 size=700x250
2026-12-02 11:46:28 UTC  CROP  P29 P29_c01.jpg scan_box=1039,1404,1208,1464 size=700x249
2026-12-02 11:46:28 UTC  CROP  P31 P31_c01.jpg scan_box=304,1554,456,1614 size=700x276
2026-12-02 11:46:29 UTC  CROP  P32 P32_c01.jpg scan_box=877,1516,1025,1571 size=700x260
2026-12-02 11:46:29 UTC  CROP  X01 X01_c01.jpg scan_box=1235,140,1411,211 size=700x282 on=G01
2026-12-02 11:46:30 UTC  CROP  X02 X02_c01.jpg scan_box=814,933,904,980 size=700x366 on=G03
2026-12-02 11:48:12 UTC  READINGS  places=19 letters=38 seen_sha256=eca2d84c0d33efbf44b2df10b60c6305b6b868fb19d034a73259bfaded387e59
2026-12-02 11:52:25 UTC  CROP  X03 X03_c01.jpg scan_box=955,883,1150,973 size=700x323 on=G03
2026-12-02 11:53:04 UTC  CROP  X04 X04_c01.jpg scan_box=307,1555,407,1616 size=700x427 on=G05
2026-12-02 11:55:14 UTC  APPLY  places=19 changed=15 page_sha256=ae0061f815b5b9da5d3aab0de55e775cc1e001b6c6a39a2471d339137014d019 answers_sha256=2cd4cd099337b1bd1b003552374cdb050f1c0fde5e16f45b67f0e4bb92c94427 unknown_commands=0
2026-12-02 11:55:15 UTC  DONE  all conditions hold
2026-12-02 12:13:41 UTC  DONE  all conditions hold
```
