# How the run worked: Q157x3_53_157-3_264

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_53_157-3_264

Page: cote 157-3, scan 264. Written by tools/done.py from out/progress.log, 2026-12-03 20:44:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 6 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:41:56 UTC  PLACES  places=6 pictures=5 his=0 placed_by_map=12
2026-12-03 20:42:05 UTC  CROP  P05 P05_c01.jpg scan_box=931,492,1137,593 size=700x343
2026-12-03 20:42:05 UTC  CROP  P06 P06_c01.jpg scan_box=1264,745,1553,881 size=700x329
2026-12-03 20:42:05 UTC  CROP  P08 P08_c01.jpg scan_box=676,977,901,1097 size=700x373
2026-12-03 20:42:05 UTC  CROP  P10 P10_c01.jpg scan_box=630,1937,862,2053 size=700x350
2026-12-03 20:42:05 UTC  CROP  P11 P11_c01.jpg scan_box=596,2120,822,2232 size=700x347
2026-12-03 20:42:05 UTC  CROP  P12 P12_c01.jpg scan_box=426,2199,638,2325 size=700x416
2026-12-03 20:42:05 UTC  CROP  X01 X01_c01.jpg scan_box=433,306,597,407 size=700x431 on=G02
2026-12-03 20:42:05 UTC  CROP  X02 X02_c01.jpg scan_box=271,1211,1635,1586 size=700x192 on=page.jpg
2026-12-03 20:42:14 UTC  READINGS  places=6 letters=6 seen_sha256=4be9ad779af8d7816e1d4932fb5d151c33a947e65806f81d8b568867c2647187
2026-12-03 20:42:18 UTC  CROP  X03 X03_c01.jpg scan_box=135,2179,742,2355 size=700x203 on=page.jpg
2026-12-03 20:42:18 UTC  CROP  X04 X04_c01.jpg scan_box=87,243,423,410 size=700x348 on=page.jpg
2026-12-03 20:42:35 UTC  APPLY  places=6 changed=6 page_sha256=c102a7832f8c70995c4eb04cc23f5f5d7404d62448d4f8ac9c3e0efd0635314d answers_sha256=513406fae051e66ebe95bdfd515748872c566494f85e895439168e1b4ea64899 unknown_commands=0
2026-12-03 20:42:35 UTC  DONE  all conditions hold
2026-12-03 20:44:16 UTC  DONE  all conditions hold
```
