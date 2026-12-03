# How the run worked: Q57_14_57_201

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_14_57_201

Page: cote 57, scan 201. Written by tools/done.py from out/progress.log, 2026-12-03 14:50:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 4 |
| open | 11 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 11 |
| low | 5 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 11 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:28:45 UTC  PLACES  places=22 pictures=6 his=0 placed_by_map=30
2026-12-03 14:30:14 UTC  CROP  P01 P01_c01.jpg scan_box=1068,22,1161,84 size=700x467
2026-12-03 14:30:14 UTC  CROP  P02 P02_c01.jpg scan_box=1107,372,1227,423 size=700x298
2026-12-03 14:30:15 UTC  CROP  P03 P03_c01.jpg scan_box=269,436,352,502 size=700x557
2026-12-03 14:30:15 UTC  CROP  P05 P05_c01.jpg scan_box=1072,594,1205,682 size=700x463
2026-12-03 14:30:15 UTC  CROP  P06 P06_c01.jpg scan_box=331,725,445,790 size=700x399
2026-12-03 14:30:15 UTC  CROP  P08 P08_c01.jpg scan_box=1146,756,1659,874 size=700x161
2026-12-03 14:30:15 UTC  CROP  P10 P10_c01.jpg scan_box=754,1104,997,1194 size=700x259
2026-12-03 14:30:15 UTC  CROP  P11 P11_c01.jpg scan_box=1160,1109,1254,1168 size=700x439
2026-12-03 14:30:15 UTC  CROP  P12 P12_c01.jpg scan_box=1160,1198,1454,1288 size=700x214
2026-12-03 14:30:16 UTC  CROP  P13 P13_c01.jpg scan_box=806,1320,897,1404 size=700x646
2026-12-03 14:30:16 UTC  CROP  P15 P15_c01.jpg scan_box=785,1390,1000,1463 size=700x238
2026-12-03 14:30:16 UTC  CROP  P16 P16_c01.jpg scan_box=1334,1384,1533,1456 size=700x253
2026-12-03 14:30:16 UTC  CROP  P17 P17_c01.jpg scan_box=998,1488,1591,1562 size=700x87
2026-12-03 14:30:16 UTC  CROP  P18 P18_c01.jpg scan_box=1271,1532,1508,1606 size=700x219
2026-12-03 14:30:17 UTC  CROP  P20 P20_c01.jpg scan_box=753,1681,842,1739 size=700x456
2026-12-03 14:30:17 UTC  CROP  P23 P23_c01.jpg scan_box=616,1753,969,1855 size=700x202
2026-12-03 14:30:17 UTC  CROP  P24 P24_c01.jpg scan_box=1269,1749,1594,1846 size=700x209
2026-12-03 14:30:17 UTC  CROP  P26 P26_c01.jpg scan_box=937,1899,1073,1998 size=700x510
2026-12-03 14:30:17 UTC  CROP  P28 P28_c01.jpg scan_box=769,2032,846,2118 size=627x700
2026-12-03 14:30:17 UTC  CROP  P30 P30_c01.jpg scan_box=1241,2040,1560,2126 size=700x189
2026-12-03 14:30:18 UTC  CROP  P31 P31_c01.jpg scan_box=71,1673,372,1903 size=700x535 on=G05
2026-12-03 14:31:46 UTC  READINGS  places=22 letters=44 seen_sha256=193c44a52d490b908e28f671a43ca53315198dcebe72139b9d6b72f5e48643d8
2026-12-03 14:34:02 UTC  CROP  X01 X01_c01.jpg scan_box=1255,1310,1428,1379 size=700x279 on=G04
2026-12-03 14:35:35 UTC  APPLY  places=22 changed=10 page_sha256=d5d6523f889257e423887fd191bde84359a556681f9e0130d99b80a23a132aa8 answers_sha256=9afe6cbb414e231cdc66eaa0fa919a58c4db2caebfd3098178f7b011f982290b unknown_commands=0
2026-12-03 14:35:35 UTC  DONE  all conditions hold
2026-12-03 14:44:36 UTC  DONE  all conditions hold
2026-12-03 14:50:05 UTC  DONE  all conditions hold
```
