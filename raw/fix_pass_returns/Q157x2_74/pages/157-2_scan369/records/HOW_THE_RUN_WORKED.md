# How the run worked: Q157x2_74_157-2_369

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_74_157-2_369

Page: cote 157-2, scan 369. Written by tools/done.py from out/progress.log, 2026-12-03 15:53:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:49:03 UTC  PLACES  places=7 pictures=4 his=0 placed_by_map=17
2026-12-03 15:49:58 UTC  CROP  P03 P03_c01.jpg scan_box=859,272,1090,361 size=700x270
2026-12-03 15:49:58 UTC  CROP  P06 P06_c01.jpg scan_box=934,864,1076,956 size=700x454
2026-12-03 15:49:59 UTC  CROP  P07 P07_c01.jpg scan_box=1100,815,1428,936 size=700x258
2026-12-03 15:49:59 UTC  CROP  P07 P07_c02.jpg scan_box=1223,818,1357,919 size=700x528
2026-12-03 15:49:59 UTC  CROP  P08 P08_c01.jpg scan_box=1122,944,1254,1028 size=700x445
2026-12-03 15:50:00 UTC  CROP  P10 P10_c01.jpg scan_box=1268,1244,1505,1325 size=700x239
2026-12-03 15:50:00 UTC  CROP  P11 P11_c01.jpg scan_box=722,1400,1202,1523 size=700x179
2026-12-03 15:50:00 UTC  CROP  P11 P11_c02.jpg scan_box=1039,1401,1198,1489 size=700x387
2026-12-03 15:50:01 UTC  CROP  P14 P14_c01.jpg scan_box=550,1780,892,1920 size=700x287
2026-12-03 15:51:29 UTC  READINGS  places=7 letters=7 seen_sha256=98722c3c2dbc203032306764d4b678e5387f1de28677c680387b1a1d356735da
2026-12-03 15:53:22 UTC  APPLY  places=7 changed=6 page_sha256=3cc1ca7ea535e24ad80030ed1c423a67ae6e3526ec28d3a07a7e24f3e5172e8a answers_sha256=bbc10688102b6a74b48324d8836be87286043003749ddda7f7deaeefac28c11c unknown_commands=0
2026-12-03 15:53:22 UTC  DONE  all conditions hold
```
