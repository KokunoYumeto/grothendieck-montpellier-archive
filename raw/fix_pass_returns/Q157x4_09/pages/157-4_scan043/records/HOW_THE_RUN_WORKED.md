# How the run worked: Q157x4_09_157-4_043

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_09_157-4_043

Page: cote 157-4, scan 43. Written by tools/done.py from out/progress.log, 2026-12-03 16:09:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:04:39 UTC  PLACES  places=6 pictures=4 his=0 placed_by_map=15
2026-12-03 16:05:24 UTC  CROP  P02 P02_c01.jpg scan_box=1053,283,1386,434 size=700x317
2026-12-03 16:05:24 UTC  CROP  P09 P09_c01.jpg scan_box=468,1553,848,1826 size=700x503
2026-12-03 16:05:24 UTC  CROP  P09 P09_c02.jpg scan_box=809,1518,1168,1729 size=700x411
2026-12-03 16:05:24 UTC  CROP  P10 P10_c01.jpg scan_box=898,1817,1043,1886 size=700x333
2026-12-03 16:05:24 UTC  CROP  P12 P12_c01.jpg scan_box=694,1893,979,2010 size=700x287
2026-12-03 16:05:25 UTC  CROP  P13 P13_c01.jpg scan_box=318,2019,520,2119 size=700x347
2026-12-03 16:05:25 UTC  CROP  P15 P15_c01.jpg scan_box=324,2265,465,2336 size=700x352
2026-12-03 16:05:25 UTC  CROP  X01 X01_c01.jpg scan_box=768,1822,865,1894 size=700x520 on=G04
2026-12-03 16:06:31 UTC  READINGS  places=6 letters=6 seen_sha256=fa4e753dd73b0f4d147236ba75092554efeee19c543356a0d348e90cebe50735
2026-12-03 16:09:12 UTC  APPLY  places=6 changed=5 page_sha256=26eb5101592b24748063a3779a5d6720df6a894bae2f725b7ea1ed8ec61e5cf0 answers_sha256=264eeab486699ed5334a247db00fb6f10344110dbdff06b3d9eec9e7ebf70017 unknown_commands=0
2026-12-03 16:09:12 UTC  DONE  all conditions hold
```
