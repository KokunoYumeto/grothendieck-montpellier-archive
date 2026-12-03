# How the run worked: Q157x1_40_157-1_201

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_40_157-1_201

Page: cote 157-1, scan 201. Written by tools/done.py from out/progress.log, 2026-12-03 16:22:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| low | 3 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:17:47 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=25
2026-12-03 16:18:42 UTC  CROP  P01 P01_c01.jpg scan_box=242,80,418,173 size=700x370
2026-12-03 16:18:43 UTC  CROP  P02 P02_c01.jpg scan_box=193,83,286,168 size=700x640
2026-12-03 16:18:43 UTC  CROP  P04 P04_c01.jpg scan_box=1181,343,1331,421 size=700x364
2026-12-03 16:18:43 UTC  CROP  P07 P07_c01.jpg scan_box=1306,571,1642,689 size=700x246
2026-12-03 16:18:43 UTC  CROP  P10 P10_c01.jpg scan_box=881,951,1074,1060 size=700x395
2026-12-03 16:18:43 UTC  CROP  P14 P14_c01.jpg scan_box=921,1450,1260,1567 size=700x242
2026-12-03 16:18:44 UTC  CROP  P15 P15_c01.jpg scan_box=1036,1659,1260,1781 size=700x381
2026-12-03 16:18:44 UTC  CROP  P16 P16_c01.jpg scan_box=856,1795,1158,1905 size=700x255
2026-12-03 16:18:44 UTC  CROP  P18 P18_c01.jpg scan_box=613,1902,954,2002 size=700x205
2026-12-03 16:18:44 UTC  CROP  P25 P25_c01.jpg scan_box=1285,2235,1584,2323 size=700x206
2026-12-03 16:20:08 UTC  READINGS  places=10 letters=10 seen_sha256=1c26f294b54931509168cb858b4e442ef3c4b9d42be9b751408ecdad0a09758a
2026-12-03 16:21:02 UTC  CROP  P01 P01_c02.jpg scan_box=718,20,830,102 size=700x512
2026-12-03 16:21:03 UTC  CROP  X01 X01_c01.jpg scan_box=813,679,912,741 size=700x438 on=G03
2026-12-03 16:21:03 UTC  CROP  X02 X02_c01.jpg scan_box=1156,1974,1282,2038 size=700x356 on=G05
2026-12-03 16:22:38 UTC  APPLY  places=10 changed=9 page_sha256=71e7f53d740f51cd2e819cd8a74e57ba6b28f10dc95f55bfad0e67b4af75a185 answers_sha256=b2bc668fe7a4ba5c1be6074b80dc7e00815a31af4d2815d6fb186de793f9c93f unknown_commands=0
2026-12-03 16:22:39 UTC  DONE  all conditions hold
```
