# How the run worked: Q91_04_91_028

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q91_04_91_028

Page: cote 91, scan 28. Written by tools/done.py from out/progress.log, 2026-12-02 13:30:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 8 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 4 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:00:43 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=19
2026-12-02 13:02:02 UTC  CROP  P02 P02_c01.jpg scan_box=1516,83,1577,161 size=547x700
2026-12-02 13:02:02 UTC  CROP  P03 P03_c01.jpg scan_box=921,322,1522,450 size=700x149
2026-12-02 13:02:02 UTC  CROP  P06 P06_c01.jpg scan_box=520,554,643,644 size=700x512
2026-12-02 13:02:03 UTC  CROP  P10 P10_c01.jpg scan_box=737,741,1290,871 size=700x165
2026-12-02 13:02:03 UTC  CROP  P11 P11_c01.jpg scan_box=297,922,490,1051 size=700x468
2026-12-02 13:02:03 UTC  CROP  P12 P12_c01.jpg scan_box=780,853,1347,977 size=700x153
2026-12-02 13:02:03 UTC  CROP  P13 P13_c01.jpg scan_box=317,1254,461,1388 size=700x651
2026-12-02 13:02:03 UTC  CROP  P14 P14_c01.jpg scan_box=320,1385,439,1486 size=700x594
2026-12-02 13:02:04 UTC  CROP  P16 P16_c01.jpg scan_box=1392,1553,1495,1624 size=700x483
2026-12-02 13:02:04 UTC  CROP  P18 P18_c01.jpg scan_box=577,1922,954,2037 size=700x214
2026-12-02 13:02:04 UTC  CROP  X01 X01_c01.jpg scan_box=277,46,577,153 size=700x250 on=G01
2026-12-02 13:02:04 UTC  CROP  X02 X02_c01.jpg scan_box=291,679,584,783 size=700x248 on=G02
2026-12-02 13:02:04 UTC  CROP  X03 X03_c01.jpg scan_box=326,1849,647,1948 size=700x216 on=G05
2026-12-02 13:03:31 UTC  READINGS  places=11 letters=21 seen_sha256=3ac2f9cb56ae6568abb50e198c376e4e848d4d15f678ada55f56cc19c8318449
2026-12-02 13:04:42 UTC  CROP  X04 X04_c01.jpg scan_box=1403,1222,1570,1304 size=700x344 on=G04
2026-12-02 13:06:09 UTC  APPLY  places=11 changed=11 page_sha256=2b0129b70960064a7a1f0669192c54ef5c4c1b9b1d8cab1b69f39fbcc57589a9 answers_sha256=e9b737cdd935431fcf6ab3fe5a4cfd4f647471fe1910b7f5959b2c118c3762cf unknown_commands=0
2026-12-02 13:06:10 UTC  DONE  all conditions hold
2026-12-02 13:06:48 UTC  APPLY  places=11 changed=11 page_sha256=0f06ae5867146e5a7b1df766df89d34ee8574baa68f0f38a6fedbeec79399076 answers_sha256=6ed630431e99cd77a3b2e8b65eb1054980e3eb91524bf734165dd44c6211450e unknown_commands=0
2026-12-02 13:06:49 UTC  DONE  all conditions hold
2026-12-02 13:30:36 UTC  DONE  all conditions hold
```
