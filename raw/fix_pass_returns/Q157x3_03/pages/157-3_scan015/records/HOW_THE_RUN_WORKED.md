# How the run worked: Q157x3_03_157-3_015

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_03_157-3_015

Page: cote 157-3, scan 15. Written by tools/done.py from out/progress.log, 2026-12-03 18:25:37 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:22:37 UTC  PLACES  places=9 pictures=5 his=0 placed_by_map=14
2026-12-03 18:23:15 UTC  CROP  P04 P04_c01.jpg scan_box=1197,178,1279,248 size=700x598
2026-12-03 18:23:15 UTC  CROP  P05 P05_c01.jpg scan_box=524,286,631,366 size=700x523
2026-12-03 18:23:15 UTC  CROP  P05 P05_c02.jpg scan_box=935,259,1056,362 size=700x596
2026-12-03 18:23:15 UTC  CROP  P06 P06_c01.jpg scan_box=1050,593,1190,664 size=700x355
2026-12-03 18:23:15 UTC  CROP  P08 P08_c01.jpg scan_box=1125,894,1231,963 size=700x456
2026-12-03 18:23:15 UTC  CROP  P09 P09_c01.jpg scan_box=1008,1089,1550,1199 size=700x142
2026-12-03 18:23:16 UTC  CROP  P10 P10_c01.jpg scan_box=557,1256,723,1359 size=700x434
2026-12-03 18:23:16 UTC  CROP  P10 P10_c02.jpg scan_box=864,1230,1011,1334 size=700x495
2026-12-03 18:23:16 UTC  CROP  P11 P11_c01.jpg scan_box=1345,1341,1572,1444 size=700x318
2026-12-03 18:23:16 UTC  CROP  P13 P13_c01.jpg scan_box=412,2222,500,2273 size=700x406
2026-12-03 18:23:16 UTC  CROP  P14 P14_c01.jpg scan_box=975,2229,1280,2307 size=700x179
2026-12-03 18:24:12 UTC  READINGS  places=9 letters=9 seen_sha256=ad3e48f3a3a607a2b43a03ab204594262f2566d5b72cb1f2f43d1eea590981fd
2026-12-03 18:25:37 UTC  APPLY  places=9 changed=7 page_sha256=f3aab024074665dc74e27c464813ea244204e07cacbfa105f5c22cba29bef130 answers_sha256=679731a7f274a3b7501555af9d2dc6f41da07f9baa3fa84e995f4397d62d72bb unknown_commands=0
2026-12-03 18:25:37 UTC  DONE  all conditions hold
```
