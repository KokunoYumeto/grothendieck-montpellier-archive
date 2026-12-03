# How the run worked: Q64_16_64_028

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_16_64_028

Page: cote 64, scan 28. Written by tools/done.py from out/progress.log, 2026-12-03 16:23:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 1 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:19:04 UTC  PLACES  places=9 pictures=6 his=0 placed_by_map=19
2026-12-03 16:19:36 UTC  CROP  P01 P01_c01.jpg scan_box=412,139,668,212 size=700x200
2026-12-03 16:19:36 UTC  CROP  P01 P01_c02.jpg scan_box=556,204,782,273 size=700x214
2026-12-03 16:19:36 UTC  CROP  P02 P02_c01.jpg scan_box=414,277,667,382 size=700x291
2026-12-03 16:19:36 UTC  CROP  P02 P02_c02.jpg scan_box=634,348,822,427 size=700x294
2026-12-03 16:19:36 UTC  CROP  P05 P05_c01.jpg scan_box=269,630,658,747 size=700x211
2026-12-03 16:19:37 UTC  CROP  P06 P06_c01.jpg scan_box=690,759,824,825 size=700x345
2026-12-03 16:19:37 UTC  CROP  P12 P12_c01.jpg scan_box=1359,1060,1641,1135 size=700x186
2026-12-03 16:19:37 UTC  CROP  P13 P13_c01.jpg scan_box=1167,1128,1646,1196 size=700x99
2026-12-03 16:19:37 UTC  CROP  P15 P15_c01.jpg scan_box=306,1445,521,1528 size=700x270
2026-12-03 16:19:38 UTC  CROP  P16 P16_c01.jpg scan_box=1199,1552,1421,1656 size=700x328
2026-12-03 16:19:38 UTC  CROP  P16 P16_c02.jpg scan_box=647,1634,782,1753 size=700x617
2026-12-03 16:19:38 UTC  CROP  P20 P20_c01.jpg scan_box=11,1507,397,1987 size=563x700
2026-12-03 16:19:38 UTC  CROP  P20 P20_c02.jpg scan_box=20,1140,344,1426 size=700x618
2026-12-03 16:20:29 UTC  READINGS  places=9 letters=18 seen_sha256=8c8a3056743d8d29c2a7daf8d378f454baffedd7e920fe4f3a0958f605054073
2026-12-03 16:21:51 UTC  CROP  P20 P20_c03.jpg scan_box=155,1029,298,1171 size=700x695
2026-12-03 16:21:51 UTC  CROP  X01 X01_c01.jpg scan_box=1220,954,1314,1028 size=700x551 on=G03
2026-12-03 16:23:28 UTC  APPLY  places=9 changed=5 page_sha256=0bbdd92344303f510a3d2ea190c3c7360e0f7f5b1dbd77a88bbe6bc9db3cfaa5 answers_sha256=db0fe9a4bbfd643f95cf8f94ff14ca05aea0ff97f9aada4b096cfe461181ac6c unknown_commands=0
2026-12-03 16:23:28 UTC  DONE  all conditions hold
```
