# How the run worked: Q130_02_130_013

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q130_02_130_013

Page: cote 130, scan 13. Written by tools/done.py from out/progress.log, 2026-12-02 13:14:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 3 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 9 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:58:56 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=24
2026-12-02 13:00:24 UTC  CROP  P04 P04_c01.jpg scan_box=1015,358,1173,465 size=700x474
2026-12-02 13:00:25 UTC  CROP  P06 P06_c01.jpg scan_box=485,462,728,578 size=700x334
2026-12-02 13:00:25 UTC  CROP  P07 P07_c01.jpg scan_box=1098,446,1589,570 size=700x177
2026-12-02 13:00:25 UTC  CROP  P09 P09_c01.jpg scan_box=362,687,553,786 size=700x363
2026-12-02 13:00:25 UTC  CROP  P12 P12_c01.jpg scan_box=710,1025,1254,1108 size=700x107
2026-12-02 13:00:26 UTC  CROP  P13 P13_c01.jpg scan_box=1432,1133,1528,1234 size=665x700
2026-12-02 13:00:26 UTC  CROP  P16 P16_c01.jpg scan_box=681,1329,1105,1477 size=700x244
2026-12-02 13:00:26 UTC  CROP  P17 P17_c01.jpg scan_box=1106,1396,1590,1472 size=700x110
2026-12-02 13:00:26 UTC  CROP  P17 P17_c02.jpg scan_box=277,1542,542,1642 size=700x264
2026-12-02 13:00:27 UTC  CROP  P19 P19_c01.jpg scan_box=946,1634,1142,1740 size=700x379
2026-12-02 13:00:27 UTC  CROP  P20 P20_c01.jpg scan_box=314,1766,658,1890 size=700x252
2026-12-02 13:00:27 UTC  CROP  P21 P21_c01.jpg scan_box=323,1910,915,2009 size=700x117
2026-12-02 13:00:27 UTC  CROP  P22 P22_c01.jpg scan_box=936,1879,1438,1973 size=700x131
2026-12-02 13:00:28 UTC  CROP  P24 P24_c01.jpg scan_box=1512,2062,1639,2125 size=700x347
2026-12-02 13:02:00 UTC  CROP  P14 P14_c01.jpg scan_box=888,1277,1187,1353 size=700x178
2026-12-02 13:02:00 UTC  CROP  X01 X01_c01.jpg scan_box=422,909,546,991 size=700x463 on=G02
2026-12-02 13:02:27 UTC  READINGS  places=13 letters=24 seen_sha256=1a11bc0ace4737a4c521c5668f73fe6a41827fb249d2e51c73790f4763f16622
2026-12-02 13:04:40 UTC  APPLY  places=13 changed=6 page_sha256=d903f07c25b3fdeeccd319355d326aa0a0c1c218d144e8fb620e6617cced947c answers_sha256=563d930b6f66952a5a4563da346fa2ee2f5fd35d953436b58464168a9e5bc889 unknown_commands=1
2026-12-02 13:04:41 UTC  DONE  all conditions hold
2026-12-02 13:06:33 UTC  APPLY  places=13 changed=6 page_sha256=6e509bd8d06c92ce390b58ebac2ad069031ed7ad7b413c00e617da9d54cfc6cc answers_sha256=374c60b30a04daeab2dc1071a2ed1a3ec54c826f9408ee1899f932f13adda1d7 unknown_commands=0
2026-12-02 13:06:33 UTC  DONE  all conditions hold
2026-12-02 13:14:22 UTC  DONE  all conditions hold
```
