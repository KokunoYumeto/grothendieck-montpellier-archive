# How the run worked: Q157x2_59_157-2_295

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_59_157-2_295

Page: cote 157-2, scan 295. Written by tools/done.py from out/progress.log, 2026-12-03 15:44:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |
| low | 9 |
| medium | 2 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:37:18 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=32
2026-12-03 15:38:47 UTC  CROP  P02 P02_c01.jpg scan_box=360,144,1006,215 size=700x77
2026-12-03 15:38:48 UTC  CROP  P03 P03_c01.jpg scan_box=999,191,1098,249 size=700x410
2026-12-03 15:38:49 UTC  CROP  P04 P04_c01.jpg scan_box=699,261,897,325 size=700x226
2026-12-03 15:38:50 UTC  CROP  P11 P11_c01.jpg scan_box=524,729,906,827 size=700x180
2026-12-03 15:38:50 UTC  CROP  P13 P13_c01.jpg scan_box=1069,796,1346,869 size=700x184
2026-12-03 15:38:51 UTC  CROP  P14 P14_c01.jpg scan_box=406,960,484,1033 size=700x655
2026-12-03 15:38:51 UTC  CROP  P17 P17_c01.jpg scan_box=951,957,1246,1080 size=700x292
2026-12-03 15:38:52 UTC  CROP  P20 P20_c01.jpg scan_box=1359,1048,1624,1138 size=700x238
2026-12-03 15:38:53 UTC  CROP  P21 P21_c01.jpg scan_box=909,1162,1283,1258 size=700x180
2026-12-03 15:38:53 UTC  CROP  P22 P22_c01.jpg scan_box=845,1283,1294,1461 size=700x278
2026-12-03 15:38:54 UTC  CROP  P24 P24_c01.jpg scan_box=868,1500,1060,1586 size=700x314
2026-12-03 15:38:55 UTC  CROP  P26 P26_c01.jpg scan_box=1355,1479,1477,1543 size=700x367
2026-12-03 15:38:56 UTC  CROP  P28 P28_c01.jpg scan_box=870,1920,1220,2105 size=700x370
2026-12-03 15:38:57 UTC  CROP  P29 P29_c01.jpg scan_box=326,2124,439,2203 size=700x489
2026-12-03 15:38:57 UTC  CROP  P31 P31_c01.jpg scan_box=1244,2139,1306,2217 size=556x700
2026-12-03 15:38:58 UTC  CROP  P32 P32_c01.jpg scan_box=785,2209,1068,2295 size=700x213
2026-12-03 15:40:17 UTC  CROP  P28 P28_c02.jpg scan_box=1056,2025,1218,2094 size=700x298
2026-12-03 15:40:18 UTC  CROP  P32 P32_c02.jpg scan_box=497,2205,643,2315 size=700x527
2026-12-03 15:40:53 UTC  READINGS  places=16 letters=16 seen_sha256=4ac55de4d57877afeaca90cd884d0b63fbe9f86cd33bd8c618c3f72d5e0518a4
2026-12-03 15:42:27 UTC  CROP  P02 P02_c02.jpg scan_box=264,199,365,271 size=700x499
2026-12-03 15:42:28 UTC  CROP  X01 X01_c01.jpg scan_box=914,338,1143,420 size=700x251 on=G01
2026-12-03 15:44:32 UTC  APPLY  places=16 changed=10 page_sha256=f2c9c8313d4bbe58b397ff5303096cdb5bd4843a6f7a9d93163dafcd20a8104d answers_sha256=a6d8b90bb4f2573b23af4f564a51a993bb2c94a53ee67f4fa0e36cc073530796 unknown_commands=0
2026-12-03 15:44:32 UTC  DONE  all conditions hold
```
