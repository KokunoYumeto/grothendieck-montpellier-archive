# How the run worked: Q157x3_35_157-3_173

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_35_157-3_173

Page: cote 157-3, scan 173. Written by tools/done.py from out/progress.log, 2026-12-03 18:18:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SENSE | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:11:37 UTC  PLACES  places=10 pictures=6 his=0 placed_by_map=19
2026-12-03 18:12:29 UTC  CROP  P01 P01_c01.jpg scan_box=196,93,298,186 size=700x638
2026-12-03 18:12:29 UTC  CROP  P03 P03_c01.jpg scan_box=419,148,648,222 size=700x226
2026-12-03 18:12:30 UTC  CROP  P06 P06_c01.jpg scan_box=1552,365,1638,479 size=528x700
2026-12-03 18:12:30 UTC  CROP  P07 P07_c01.jpg scan_box=455,480,813,602 size=700x239
2026-12-03 18:12:30 UTC  CROP  P08 P08_c01.jpg scan_box=1303,669,1368,745 size=599x700
2026-12-03 18:12:30 UTC  CROP  P09 P09_c01.jpg scan_box=593,1013,772,1142 size=700x504
2026-12-03 18:12:30 UTC  CROP  P09 P09_c02.jpg scan_box=852,989,1197,1102 size=700x229
2026-12-03 18:12:30 UTC  CROP  P14 P14_c01.jpg scan_box=618,1760,772,1851 size=700x414
2026-12-03 18:12:31 UTC  CROP  P15 P15_c01.jpg scan_box=595,1981,682,2056 size=700x603
2026-12-03 18:12:31 UTC  CROP  P16 P16_c01.jpg scan_box=482,2057,570,2129 size=700x573
2026-12-03 18:12:31 UTC  CROP  P20 P20_c01.jpg scan_box=11,1324,455,1628 size=700x479 on=page.jpg
2026-12-03 18:13:46 UTC  CROP  P20 P20_c02.jpg scan_box=3,1312,475,1684 size=700x552 on=page.jpg
2026-12-03 18:14:44 UTC  READINGS  places=10 letters=10 seen_sha256=8732db937933b5c61cbe30243f6fe5daa4e265ee468ba0320571cbd95503782c
2026-12-03 18:15:14 UTC  CROP  P14 P14_c02.jpg scan_box=1091,1734,1218,1798 size=700x353
2026-12-03 18:16:21 UTC  CROP  X01 X01_c01.jpg scan_box=1346,242,1438,309 size=700x510 on=G01
2026-12-03 18:17:01 UTC  CROP  X02 X02_c01.jpg scan_box=789,403,886,469 size=700x476 on=G01
2026-12-03 18:17:01 UTC  CROP  X03 X03_c01.jpg scan_box=761,698,867,766 size=700x449 on=G02
2026-12-03 18:18:45 UTC  APPLY  places=10 changed=11 page_sha256=cde3d412037e6794fad37e5caa83877ab36bfd33f521189ed33fcb228fd06433 answers_sha256=c5a036789d248158d894e88bac179bfd232636a4eab0f5ea92e91b6dee799095 unknown_commands=0
2026-12-03 18:18:45 UTC  DONE  all conditions hold
```
