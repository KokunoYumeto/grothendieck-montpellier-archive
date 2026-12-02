# How the run worked: Q84_02_84_066

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q84_02_84_066

Page: cote 84, scan 66. Written by tools/done.py from out/progress.log, 2026-12-02 13:12:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 4 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| changed, without a close-up | 1 |
| kept, on a close-up | 4 |

Changed without a close-up: X01 (none (G02 x0.86)).

## The log

```
2026-12-02 12:53:13 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=15
2026-12-02 12:54:30 UTC  CROP  P01 P01_c01.jpg scan_box=492,162,792,238 size=700x177
2026-12-02 12:54:30 UTC  CROP  P01 P01_c02.jpg scan_box=1354,197,1505,293 size=700x445
2026-12-02 12:54:30 UTC  CROP  P02 P02_c01.jpg scan_box=751,336,864,372 size=700x223
2026-12-02 12:54:31 UTC  CROP  P02 P02_c02.jpg scan_box=1241,356,1642,440 size=700x147
2026-12-02 12:54:31 UTC  CROP  P03 P03_c01.jpg scan_box=270,387,679,498 size=700x190
2026-12-02 12:54:31 UTC  CROP  P04 P04_c01.jpg scan_box=489,502,621,576 size=700x392
2026-12-02 12:54:31 UTC  CROP  P05 P05_c01.jpg scan_box=524,769,650,856 size=700x483
2026-12-02 12:54:32 UTC  CROP  P06 P06_c01.jpg scan_box=1188,1019,1331,1121 size=700x499
2026-12-02 12:54:32 UTC  CROP  P06 P06_c02.jpg scan_box=1362,1015,1657,1131 size=700x275
2026-12-02 12:54:32 UTC  CROP  P07 P07_c01.jpg scan_box=1082,1127,1477,1215 size=700x156
2026-12-02 12:54:33 UTC  CROP  P08 P08_c01.jpg scan_box=642,1250,758,1346 size=700x579
2026-12-02 12:54:33 UTC  CROP  P09 P09_c01.jpg scan_box=511,1424,1044,1493 size=700x91
2026-12-02 12:54:33 UTC  CROP  P10 P10_c01.jpg scan_box=997,1520,1090,1580 size=700x452
2026-12-02 12:54:33 UTC  CROP  P11 P11_c01.jpg scan_box=1515,1515,1656,1572 size=700x283
2026-12-02 12:54:34 UTC  CROP  P13 P13_c01.jpg scan_box=647,1815,739,1873 size=700x441
2026-12-02 12:54:34 UTC  CROP  P13 P13_c02.jpg scan_box=794,1786,986,1867 size=700x295
2026-12-02 12:54:34 UTC  CROP  P14 P14_c01.jpg scan_box=1449,2044,1578,2192 size=610x700
2026-12-02 12:54:34 UTC  CROP  P15 P15_c01.jpg scan_box=1156,2183,1252,2273 size=700x656
2026-12-02 12:55:46 UTC  CROP  P04 P04_c02.jpg scan_box=714,505,855,583 size=700x387
2026-12-02 12:55:46 UTC  CROP  P13 P13_c03.jpg scan_box=740,1678,1012,1759 size=700x208 on=G03
2026-12-02 12:56:28 UTC  READINGS  places=14 letters=28 seen_sha256=84a0aa6cece7e40096f75c3cbbfe04c3f897cdb2189145b5fc1fc0a4de4a86a3
2026-12-02 12:59:40 UTC  APPLY  places=14 changed=10 page_sha256=18461d7ef808bb1e133be0fff249c89c60145c494c9c30efc87776e00d96f58b answers_sha256=db8636e519ded50e15231739f8876111fc55762d3000b6402757da07fc847940 unknown_commands=0
2026-12-02 12:59:40 UTC  DONE  all conditions hold
2026-12-02 13:01:24 UTC  APPLY  places=14 changed=10 page_sha256=25a9695a580cd4a976cddd2dd550dd62479da5cade113566224e664605507eb1 answers_sha256=0afef32e3aeb9a0cf51adcd6a293c10ebfa22a27ee338729976987117449cac4 unknown_commands=0
2026-12-02 13:01:24 UTC  DONE  all conditions hold
2026-12-02 13:03:06 UTC  APPLY  places=14 changed=11 page_sha256=ad27d4524b8cab58e8723200e9c638fc562b760effdec3c5778d0c1bca885878 answers_sha256=0afef32e3aeb9a0cf51adcd6a293c10ebfa22a27ee338729976987117449cac4 unknown_commands=0
2026-12-02 13:03:06 UTC  DONE  all conditions hold
2026-12-02 13:06:12 UTC  DONE  all conditions hold
2026-12-02 13:08:00 UTC  DONE  all conditions hold
2026-12-02 13:12:42 UTC  DONE  all conditions hold
```
