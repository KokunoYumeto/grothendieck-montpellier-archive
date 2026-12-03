# How the run worked: Q157x1_41_157-1_206

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_41_157-1_206

Page: cote 157-1, scan 206. Written by tools/done.py from out/progress.log, 2026-12-03 15:46:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:39:42 UTC  PLACES  places=7 pictures=3 his=0 placed_by_map=27
2026-12-03 15:40:45 UTC  CROP  P10 P10_c01.jpg scan_box=994,465,1287,560 size=700x227
2026-12-03 15:40:47 UTC  CROP  P12 P12_c01.jpg scan_box=487,772,572,840 size=700x560
2026-12-03 15:40:48 UTC  CROP  P15 P15_c01.jpg scan_box=484,1012,564,1086 size=700x648
2026-12-03 15:40:50 UTC  CROP  P16 P16_c01.jpg scan_box=1137,1037,1587,1163 size=700x196
2026-12-03 15:40:52 UTC  CROP  P16 P16_c02.jpg scan_box=1094,1143,1481,1293 size=700x271
2026-12-03 15:40:54 UTC  CROP  P17 P17_c01.jpg scan_box=695,1472,1039,1602 size=700x265
2026-12-03 15:40:56 UTC  CROP  P20 P20_c01.jpg scan_box=734,1730,868,1832 size=700x533
2026-12-03 15:40:58 UTC  CROP  P22 P22_c01.jpg scan_box=1173,1861,1304,1948 size=700x465
2026-12-03 15:41:46 UTC  READINGS  places=7 letters=7 seen_sha256=c4a84aa51408614bc863b2d5d42e53da5fe688d5f25646d2e2872287eac3febd
2026-12-03 15:43:09 UTC  CROP  P17 P17_c02.jpg scan_box=237,1576,375,1659 size=700x421
2026-12-03 15:43:11 UTC  CROP  X01 X01_c01.jpg scan_box=905,1797,1019,1878 size=700x497 on=G03
2026-12-03 15:43:12 UTC  CROP  P27 P27_c01.jpg scan_box=1334,2117,1580,2196 size=700x225 on=G03
2026-12-03 15:46:04 UTC  APPLY  places=7 changed=5 page_sha256=491d20d1f81828f6806f201dbe60c9e5e8e3f4d3e82fb5052e0d69b1989a158e answers_sha256=29e1165bf7a973a6f2cdacd6b770c867eb2c4b165f0fe9dbac36eccdcb0c8cb4 unknown_commands=0
2026-12-03 15:46:05 UTC  DONE  all conditions hold
```
