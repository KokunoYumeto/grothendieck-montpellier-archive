# How the run worked: Q157x5_31_157-5_155

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_31_157-5_155

Page: cote 157-5, scan 155. Written by tools/done.py from out/progress.log, 2026-12-03 20:18:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| low | 4 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:11:51 UTC  PLACES  places=10 pictures=7 his=0 placed_by_map=20
2026-12-03 20:12:14 UTC  CROP  P01 P01_c01.jpg scan_box=650,1353,1190,1493 size=700x181 on=G03
2026-12-03 20:12:14 UTC  CROP  P02 P02_c01.jpg scan_box=263,1170,393,1286 size=700x625 on=G03
2026-12-03 20:12:14 UTC  CROP  P03 P03_c01.jpg scan_box=316,112,463,224 size=700x533
2026-12-03 20:12:14 UTC  CROP  P04 P04_c01.jpg scan_box=1084,134,1223,230 size=700x483
2026-12-03 20:12:14 UTC  CROP  P07 P07_c01.jpg scan_box=1132,257,1653,413 size=700x210 on=G01
2026-12-03 20:12:14 UTC  CROP  P10 P10_c01.jpg scan_box=725,810,1429,930 size=700x119 on=G02
2026-12-03 20:12:14 UTC  CROP  P15 P15_c01.jpg scan_box=250,1740,618,1882 size=700x270
2026-12-03 20:12:14 UTC  CROP  P19 P19_c01.jpg scan_box=1198,2144,1580,2246 size=700x187
2026-12-03 20:12:14 UTC  CROP  P20 P20_c01.jpg scan_box=315,2262,1148,2343 size=700x68
2026-12-03 20:12:15 UTC  CROP  P21 P21_c01.jpg scan_box=56,1542,545,2067 size=652x700
2026-12-03 20:12:15 UTC  CROP  P21 P21_c02.jpg scan_box=159,1516,631,2060 size=607x700 on=page.jpg
2026-12-03 20:12:31 UTC  READINGS  places=10 letters=10 seen_sha256=09a63b1395d0c2a217c40f9f5b439494be6f4a6ab208625c0dddbf03be9348cb
2026-12-03 20:12:36 UTC  CROP  P02 P02_c02.jpg scan_box=227,110,311,224 size=516x700
2026-12-03 20:13:16 UTC  APPLY  places=10 changed=6 page_sha256=d50e5f0ebcd23340acc7547f1506ac2b38cfae7112ebec8f464819aded9f410f answers_sha256=b4470d5557021558d0c1a77ffde5439868ebdb6ef20cf9bf5243344c7e9a6119 unknown_commands=0
2026-12-03 20:13:16 UTC  DONE  all conditions hold
2026-12-03 20:18:30 UTC  DONE  all conditions hold
```
