# How the run worked: Q157x4_01_157-4_006

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_01_157-4_006

Page: cote 157-4, scan 6. Written by tools/done.py from out/progress.log, 2026-12-03 16:31:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| low | 2 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:09:51 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=21
2026-12-03 16:11:27 UTC  CROP  P01 P01_c01.jpg scan_box=749,518,1040,680 size=700x390
2026-12-03 16:11:27 UTC  CROP  P02 P02_c01.jpg scan_box=1170,603,1269,703 size=693x700
2026-12-03 16:11:27 UTC  CROP  P03 P03_c01.jpg scan_box=516,744,626,825 size=700x515
2026-12-03 16:11:27 UTC  CROP  P05 P05_c01.jpg scan_box=765,791,1203,902 size=700x177
2026-12-03 16:11:28 UTC  CROP  P06 P06_c01.jpg scan_box=389,979,694,1090 size=700x255
2026-12-03 16:11:28 UTC  CROP  P07 P07_c01.jpg scan_box=1336,1022,1418,1103 size=700x691
2026-12-03 16:11:28 UTC  CROP  P10 P10_c01.jpg scan_box=1241,1200,1573,1303 size=700x217
2026-12-03 16:11:28 UTC  CROP  P15 P15_c01.jpg scan_box=886,1630,1131,1718 size=700x251
2026-12-03 16:11:29 UTC  CROP  P16 P16_c01.jpg scan_box=1415,1752,1547,1846 size=700x498 on=G04
2026-12-03 16:11:29 UTC  CROP  P17 P17_c01.jpg scan_box=360,1952,442,2007 size=700x470
2026-12-03 16:11:29 UTC  CROP  P18 P18_c01.jpg scan_box=681,1911,772,1979 size=700x523
2026-12-03 16:11:29 UTC  CROP  P19 P19_c01.jpg scan_box=1036,1862,1316,1967 size=700x262
2026-12-03 16:11:30 UTC  CROP  P20 P20_c01.jpg scan_box=662,2001,766,2083 size=700x552
2026-12-03 16:11:30 UTC  CROP  P21 P21_c01.jpg scan_box=831,2002,1324,2128 size=700x179
2026-12-03 16:11:30 UTC  CROP  P21 P21_c02.jpg scan_box=1181,1955,1681,2115 size=700x224 on=page.jpg
2026-12-03 16:14:42 UTC  READINGS  places=13 letters=13 seen_sha256=5ea0b9fc92782754683edb372f7c85fff997929f7485bb1bbeb1fb3bb7474e1b
2026-12-03 16:18:36 UTC  CROP  X01 X01_c01.jpg scan_box=1178,605,1348,704 size=700x408 on=G01
2026-12-03 16:21:11 UTC  APPLY  places=13 changed=13 page_sha256=63f79badf164a24af81caf21c62f79c89a6c527e5608b6cd7758d65e27283015 answers_sha256=11d28cc790d1a72553f95136a533432174ef5a30006adc7e140404ce61fa4393 unknown_commands=0
2026-12-03 16:21:11 UTC  DONE  all conditions hold
2026-12-03 16:23:37 UTC  APPLY  places=13 changed=13 page_sha256=63f79badf164a24af81caf21c62f79c89a6c527e5608b6cd7758d65e27283015 answers_sha256=e33ef0bd02a06d818ddaa65260f4bf986cf487d090e571a9702728bcdaf6155d unknown_commands=0
2026-12-03 16:23:37 UTC  DONE  all conditions hold
2026-12-03 16:31:28 UTC  DONE  all conditions hold
```
