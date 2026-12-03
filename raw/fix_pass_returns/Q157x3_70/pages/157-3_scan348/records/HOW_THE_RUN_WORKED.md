# How the run worked: Q157x3_70_157-3_348

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_70_157-3_348

Page: cote 157-3, scan 348. Written by tools/done.py from out/progress.log, 2026-12-03 20:15:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 3 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 5 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

3 places listed.

| by choice | places |
|---|---|
| mine | 1 |
| open | 2 |

| decided by | places |
|---|---|
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:08:05 UTC  PLACES  places=3 pictures=2 his=0 placed_by_map=3
2026-12-03 20:08:21 UTC  CROP  P01 P01_c01.jpg scan_box=773,17,887,65 size=700x295
2026-12-03 20:08:21 UTC  CROP  P02 P02_c01.jpg scan_box=618,55,1061,122 size=700x106
2026-12-03 20:08:21 UTC  CROP  P03 P03_c01.jpg scan_box=586,522,1089,773 size=700x349
2026-12-03 20:08:21 UTC  CROP  P03 P03_c02.jpg scan_box=564,1843,1203,2134 size=700x319
2026-12-03 20:08:21 UTC  CROP  P03 P03_c03.jpg scan_box=185,1303,943,1573 size=700x249
2026-12-03 20:08:38 UTC  READINGS  places=3 letters=3 seen_sha256=3ea9ea46b8379b6580d376b36e3bec61550efa28e10d0ec45238bda0c6456b34
2026-12-03 20:09:18 UTC  APPLY  places=3 changed=3 page_sha256=32357bd60328547cd179128c13c6bc188d8ccdc7fba16704ba4eedb8f2f7d26f answers_sha256=fb50e00f0ed09a461e8f73ceed529bec289b2aabed73e860730109fe7942be4a unknown_commands=1
2026-12-03 20:09:18 UTC  DONE  all conditions hold
2026-12-03 20:09:22 UTC  APPLY  places=3 changed=3 page_sha256=7af0fd01ac7d7504fec6c8746843358e78372cc9a07d2a8a6016f4ddbe305814 answers_sha256=df60790feea73e17022774cba899371ccfb445382c1f67127a3fd21f04076e67 unknown_commands=0
2026-12-03 20:09:22 UTC  DONE  all conditions hold
2026-12-03 20:15:28 UTC  DONE  all conditions hold
```
