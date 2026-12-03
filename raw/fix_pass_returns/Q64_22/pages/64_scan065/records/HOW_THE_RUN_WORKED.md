# How the run worked: Q64_22_64_065

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_22_64_065

Page: cote 64, scan 65. Written by tools/done.py from out/progress.log, 2026-12-03 15:49:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 1 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, on a close-up | 3 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:45:27 UTC  PLACES  places=5 pictures=3 his=0 placed_by_map=14
2026-12-03 15:46:40 UTC  CROP  P02 P02_c01.jpg scan_box=445,276,523,357 size=674x700
2026-12-03 15:46:40 UTC  CROP  P03 P03_c01.jpg scan_box=618,354,812,439 size=700x307
2026-12-03 15:46:41 UTC  CROP  P06 P06_c01.jpg scan_box=856,772,1105,864 size=700x259
2026-12-03 15:46:41 UTC  CROP  P12 P12_c01.jpg scan_box=244,1379,624,1469 size=700x166
2026-12-03 15:46:41 UTC  CROP  P12 P12_c02.jpg scan_box=611,1310,864,1428 size=700x326
2026-12-03 15:46:41 UTC  CROP  X01 X01_c01.jpg scan_box=1118,958,1326,1082 size=700x417 on=G03
2026-12-03 15:46:42 UTC  CROP  P05 P05_c01.jpg scan_box=247,560,843,676 size=700x136 on=G02
2026-12-03 15:47:35 UTC  READINGS  places=5 letters=10 seen_sha256=2441d7b6289f789289e9dbdbfa148103a79ce91b3a1762fc0a3fd5716dc977af
2026-12-03 15:49:24 UTC  APPLY  places=5 changed=1 page_sha256=447acc5b2942d8c4d62cbdc98d720023cb7615d65d14aa9129d2a2dc5826b395 answers_sha256=a5af8e5e78cdf6da2dc97bd6ec7a7a318a82d145bba82ec9e382ee8fc8465738 unknown_commands=0
2026-12-03 15:49:24 UTC  DONE  all conditions hold
2026-12-03 15:49:47 UTC  DONE  all conditions hold
```
