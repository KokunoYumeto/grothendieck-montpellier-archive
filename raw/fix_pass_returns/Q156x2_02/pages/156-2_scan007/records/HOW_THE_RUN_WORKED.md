# How the run worked: Q156x2_02_156-2_007

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x2_02_156-2_007

Page: cote 156-2, scan 7. Written by tools/done.py from out/progress.log, 2026-12-03 14:29:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SKELETON | 5 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 10 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 6 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:21:01 UTC  PLACES  places=15 pictures=6 his=0 placed_by_map=20
2026-12-03 14:22:18 UTC  CROP  P05 P05_c01.jpg scan_box=1305,291,1383,357 size=700x592
2026-12-03 14:22:19 UTC  CROP  P08 P08_c01.jpg scan_box=489,644,680,711 size=700x246
2026-12-03 14:22:19 UTC  CROP  P09 P09_c01.jpg scan_box=714,704,1082,781 size=700x146
2026-12-03 14:22:20 UTC  CROP  P10 P10_c01.jpg scan_box=187,876,495,1000 size=700x282 on=page.jpg
2026-12-03 14:22:20 UTC  CROP  P11 P11_c01.jpg scan_box=1343,1019,1633,1155 size=700x328
2026-12-03 14:22:20 UTC  CROP  P12 P12_c01.jpg scan_box=497,1195,645,1286 size=700x430
2026-12-03 14:22:21 UTC  CROP  P19 P19_c01.jpg scan_box=1267,2067,1520,2166 size=700x274
2026-12-03 14:22:21 UTC  CROP  P20 P20_c01.jpg scan_box=899,2184,1048,2261 size=700x362
2026-12-03 14:24:04 UTC  CROP  P10 P10_c02.jpg scan_box=1215,852,1666,982 size=700x202
2026-12-03 14:24:04 UTC  CROP  P21 P21_c01.jpg scan_box=361,921,573,1147 size=657x700
2026-12-03 14:24:04 UTC  CROP  P22 P22_c01.jpg scan_box=94,1653,332,1901 size=672x700
2026-12-03 14:24:05 UTC  CROP  P23 P23_c01.jpg scan_box=53,2061,257,2284 size=640x700
2026-12-03 14:24:45 UTC  CROP  P21 P21_c02.jpg scan_box=19,1306,336,1784 size=464x700
2026-12-03 14:24:45 UTC  CROP  P23 P23_c02.jpg scan_box=11,2032,251,2359 size=514x700 on=page.jpg
2026-12-03 14:25:33 UTC  READINGS  places=15 letters=30 seen_sha256=b088fea40e540e01cf855ee0cc52c613883544147c798a3fb8ea64bca01e0f65
2026-12-03 14:27:00 UTC  CROP  P18 P18_c01.jpg scan_box=1400,1974,1573,2059 size=700x344
2026-12-03 14:27:01 UTC  CROP  P22 P22_c02.jpg scan_box=532,777,891,1180 size=624x700 on=G04
2026-12-03 14:27:01 UTC  CROP  P23 P23_c03.jpg scan_box=359,1962,532,2135 size=700x700 on=G05
2026-12-03 14:29:04 UTC  APPLY  places=15 changed=6 page_sha256=11359d77850e2947501f4075994fa078cd7be51071e3dd85c28f02ce61d1a189 answers_sha256=99d4b75f0262e9f3c89887f23cd638b86fba0046acba10ab018e445e33ffc842 unknown_commands=0
2026-12-03 14:29:05 UTC  DONE  all conditions hold
```
