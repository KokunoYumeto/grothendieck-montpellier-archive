# How the run worked: Q157x3_02_157-3_011

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_02_157-3_011

Page: cote 157-3, scan 11. Written by tools/done.py from out/progress.log, 2026-12-03 19:01:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:56:04 UTC  PLACES  places=5 pictures=5 his=0 placed_by_map=11
2026-12-03 18:57:06 UTC  CROP  P01 P01_c01.jpg scan_box=729,168,1213,434 size=700x385
2026-12-03 18:57:06 UTC  CROP  P01 P01_c02.jpg scan_box=1286,159,1652,426 size=700x511
2026-12-03 18:57:06 UTC  CROP  P02 P02_c01.jpg scan_box=289,588,389,672 size=700x588
2026-12-03 18:57:06 UTC  CROP  P03 P03_c01.jpg scan_box=294,898,452,993 size=700x421
2026-12-03 18:57:06 UTC  CROP  P10 P10_c01.jpg scan_box=1010,2108,1280,2225 size=700x303
2026-12-03 18:57:06 UTC  CROP  P10 P10_c02.jpg scan_box=1232,2064,1670,2172 size=700x173
2026-12-03 18:57:06 UTC  CROP  P12 P12_c01.jpg scan_box=3,1079,371,1522 size=581x700 on=page.jpg
2026-12-03 18:58:15 UTC  CROP  P12 P12_c02.jpg scan_box=71,1294,239,1474 size=653x700 on=page.jpg
2026-12-03 18:58:26 UTC  READINGS  places=5 letters=5 seen_sha256=5f3e8e00a74697cecb9aa08696065782093d2cb0262bd0e24978b02003d29ac1
2026-12-03 18:59:30 UTC  CROP  X01 X01_c01.jpg scan_box=1387,1715,1585,1807 size=700x325 on=G03
2026-12-03 19:00:52 UTC  APPLY  places=5 changed=5 page_sha256=c1bd0e746b97e398d7eba08edcdf1297ba5e828ddf46b911912f8150448a0fd6 answers_sha256=1d07c476696afb02a85598a391572fa668729f9140d790ab89232aeb7ee9588f unknown_commands=0
2026-12-03 19:00:52 UTC  DONE  all conditions hold
2026-12-03 19:01:53 UTC  DONE  all conditions hold
```
