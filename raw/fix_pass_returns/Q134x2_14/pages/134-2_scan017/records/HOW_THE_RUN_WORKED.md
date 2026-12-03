# How the run worked: Q134x2_14_134-2_017

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_14_134-2_017

Page: cote 134-2, scan 17. Written by tools/done.py from out/progress.log, 2026-12-03 08:25:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 3 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:07:21 UTC  PLACES  places=8 pictures=8 his=0 placed_by_map=29
2026-12-03 08:08:11 UTC  CROP  P04 P04_c01.jpg scan_box=1419,585,1521,642 size=700x391
2026-12-03 08:08:11 UTC  CROP  P12 P12_c01.jpg scan_box=781,965,878,1016 size=700x368
2026-12-03 08:08:11 UTC  CROP  P14 P14_c01.jpg scan_box=450,1023,744,1125 size=700x243
2026-12-03 08:08:12 UTC  CROP  P14 P14_c02.jpg scan_box=786,1029,1053,1090 size=700x160
2026-12-03 08:08:12 UTC  CROP  P14 P14_c03.jpg scan_box=1049,1028,1363,1089 size=700x136
2026-12-03 08:08:12 UTC  CROP  P15 P15_c01.jpg scan_box=188,1090,390,1171 size=700x281
2026-12-03 08:08:12 UTC  CROP  P16 P16_c01.jpg scan_box=809,1122,990,1172 size=700x193
2026-12-03 08:08:12 UTC  CROP  P17 P17_c01.jpg scan_box=496,1174,706,1220 size=700x153
2026-12-03 08:08:12 UTC  CROP  P19 P19_c01.jpg scan_box=687,1304,748,1366 size=689x700
2026-12-03 08:08:13 UTC  CROP  P23 P23_c01.jpg scan_box=260,1546,514,1602 size=700x154
2026-12-03 08:09:33 UTC  READINGS  places=8 letters=8 seen_sha256=db3e2df92b1f7833c43a084fbdef7b6b1a124a579b335ac192ee09fdcd8660b4
2026-12-03 08:10:50 UTC  CROP  P19 P19_c02.jpg scan_box=469,1301,648,1374 size=700x285
2026-12-03 08:10:50 UTC  CROP  X01 X01_c01.jpg scan_box=654,969,786,1019 size=700x265 on=G03
2026-12-03 08:12:08 UTC  APPLY  places=8 changed=6 page_sha256=7c0d291629d004d82cc981d58ccd6f041827215290abd2ac81eb31bb134e0db7 answers_sha256=da4fa0ec43a94df77ab5e4d96368e636c6bd84e57005e9e2eb2a9df06ad2941b unknown_commands=0
2026-12-03 08:12:08 UTC  DONE  all conditions hold
2026-12-03 08:25:01 UTC  DONE  all conditions hold
```
