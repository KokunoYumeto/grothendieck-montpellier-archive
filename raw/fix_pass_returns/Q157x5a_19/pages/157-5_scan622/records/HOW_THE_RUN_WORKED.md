# How the run worked: Q157x5a_19_157-5_622

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_19_157-5_622

Page: cote 157-5, scan 622. Written by tools/done.py from out/progress.log, 2026-12-03 16:01:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:57:42 UTC  PLACES  places=7 pictures=4 his=0 placed_by_map=14
2026-12-03 15:58:51 UTC  CROP  P01 P01_c01.jpg scan_box=253,114,350,205 size=700x657
2026-12-03 15:58:51 UTC  CROP  P02 P02_c01.jpg scan_box=377,226,479,320 size=700x645
2026-12-03 15:58:52 UTC  CROP  P03 P03_c01.jpg scan_box=1323,288,1552,381 size=700x284
2026-12-03 15:58:52 UTC  CROP  P03 P03_c02.jpg scan_box=938,394,1139,499 size=700x366
2026-12-03 15:58:52 UTC  CROP  P04 P04_c01.jpg scan_box=227,527,379,644 size=700x539
2026-12-03 15:58:52 UTC  CROP  P06 P06_c01.jpg scan_box=486,732,965,834 size=700x149
2026-12-03 15:58:53 UTC  CROP  P07 P07_c01.jpg scan_box=757,899,1053,1125 size=700x534
2026-12-03 15:58:53 UTC  CROP  P07 P07_c02.jpg scan_box=990,851,1384,984 size=700x236
2026-12-03 15:58:53 UTC  CROP  P08 P08_c01.jpg scan_box=842,1111,1308,1247 size=700x204
2026-12-03 15:58:53 UTC  CROP  X01 X01_c01.jpg scan_box=689,1771,1114,1907 size=700x224 on=G04
2026-12-03 15:59:45 UTC  READINGS  places=7 letters=7 seen_sha256=65feedcd7b3e9ce8290358a1f7e383ada4908726d0f38195c0f1fc395b959fb4
2026-12-03 16:01:40 UTC  APPLY  places=7 changed=6 page_sha256=f2bba5c90b2c570c2f0dac148f6f8e5b34b4215759a5e88913d3d9e1c4e2319f answers_sha256=d061d66039d1556eb299d0cbd12b59666edf6c257207dd98e515924ca10b7e06 unknown_commands=0
2026-12-03 16:01:40 UTC  DONE  all conditions hold
```
