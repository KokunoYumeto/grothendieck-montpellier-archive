# How the run worked: Q100_03_100_011

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q100_03_100_011

Page: cote 100, scan 11. Written by tools/done.py from out/progress.log, 2026-12-02 13:16:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 18 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 14 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:50:00 UTC  PLACES  places=22 pictures=5 his=0 placed_by_map=35
2026-12-02 12:52:25 UTC  CROP  P01 P01_c01.jpg scan_box=238,75,542,149 size=700x170
2026-12-02 12:52:25 UTC  CROP  P02 P02_c01.jpg scan_box=1103,62,1202,149 size=700x615
2026-12-02 12:52:25 UTC  CROP  P03 P03_c01.jpg scan_box=1235,68,1559,143 size=700x162
2026-12-02 12:52:25 UTC  CROP  P04 P04_c01.jpg scan_box=258,378,511,498 size=700x332
2026-12-02 12:52:25 UTC  CROP  P07 P07_c01.jpg scan_box=708,762,1082,867 size=700x197
2026-12-02 12:52:26 UTC  CROP  P08 P08_c01.jpg scan_box=272,892,577,991 size=700x227
2026-12-02 12:52:26 UTC  CROP  P09 P09_c01.jpg scan_box=786,844,1000,944 size=700x327
2026-12-02 12:52:26 UTC  CROP  P13 P13_c01.jpg scan_box=499,1049,1164,1165 size=700x122
2026-12-02 12:52:26 UTC  CROP  P15 P15_c01.jpg scan_box=567,1137,936,1263 size=700x239
2026-12-02 12:52:26 UTC  CROP  P16 P16_c01.jpg scan_box=292,1257,498,1386 size=700x438
2026-12-02 12:52:27 UTC  CROP  P17 P17_c01.jpg scan_box=871,1248,1104,1355 size=700x321
2026-12-02 12:52:27 UTC  CROP  P19 P19_c01.jpg scan_box=910,1328,1166,1462 size=700x366
2026-12-02 12:52:28 UTC  CROP  P21 P21_c01.jpg scan_box=1248,1427,1504,1518 size=700x249
2026-12-02 12:52:28 UTC  CROP  P24 P24_c01.jpg scan_box=1057,1503,1394,1601 size=700x204
2026-12-02 12:52:28 UTC  CROP  P25 P25_c01.jpg scan_box=640,1596,858,1699 size=700x331
2026-12-02 12:52:28 UTC  CROP  P26 P26_c01.jpg scan_box=808,1643,960,1732 size=700x410
2026-12-02 12:52:29 UTC  CROP  P27 P27_c01.jpg scan_box=1182,1579,1511,1660 size=700x172
2026-12-02 12:52:29 UTC  CROP  P36 P36_c01.jpg scan_box=1282,2003,1451,2086 size=700x344
2026-12-02 12:52:29 UTC  CROP  P36 P36_c02.jpg scan_box=715,2093,860,2170 size=700x372
2026-12-02 12:52:29 UTC  CROP  P38 P38_c01.jpg scan_box=19,1533,244,1711 size=700x554 on=page.jpg
2026-12-02 12:52:30 UTC  CROP  P39 P39_c01.jpg scan_box=233,1960,444,2114 size=700x511 on=G05
2026-12-02 12:52:30 UTC  CROP  P40 P40_c01.jpg scan_box=1259,890,1377,963 size=700x433 on=G03
2026-12-02 12:55:04 UTC  CROP  P24 P24_c02.jpg scan_box=940,1528,1148,1674 size=700x491
2026-12-02 12:55:04 UTC  CROP  P36 P36_c03.jpg scan_box=886,2012,1245,2102 size=700x175
2026-12-02 12:55:50 UTC  READINGS  places=22 letters=41 seen_sha256=8f812b63764cd59c360fff77e94fd596abb917aed3d295fe7dc10c67f7466ae6
2026-12-02 12:58:42 UTC  CROP  P36 P36_c04.jpg scan_box=998,2073,1150,2160 size=700x401
2026-12-02 13:00:32 UTC  APPLY  places=22 changed=7 page_sha256=a5e2c0d47b0ea6d2a9c09b38503fed50babe188d5ee6bd44b65cab994a498f69 answers_sha256=0c1f1d25d9a4c99349f796bb7058134d9136b439e55c00621fd024190c4f3e28 unknown_commands=0
2026-12-02 13:00:32 UTC  DONE  all conditions hold
2026-12-02 13:13:26 UTC  APPLY  places=22 changed=7 page_sha256=a5e2c0d47b0ea6d2a9c09b38503fed50babe188d5ee6bd44b65cab994a498f69 answers_sha256=2667fe901e665998a1bab650cf09818537274b89e70c49fbee2b5c50d36d0547 unknown_commands=0
2026-12-02 13:13:26 UTC  DONE  all conditions hold
2026-12-02 13:16:18 UTC  DONE  all conditions hold
```
