# How the run worked: Q29_09_29_216

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_09_29_216

Page: cote 29, scan 216. Written by tools/done.py from out/progress.log, 2026-12-03 14:12:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 4 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 9 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 8 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:07:32 UTC  PLACES  places=13 pictures=3 his=0 placed_by_map=13
2026-12-03 14:08:43 UTC  CROP  P02 P02_c01.jpg scan_box=290,171,440,233 size=700x289
2026-12-03 14:08:43 UTC  CROP  P03 P03_c01.jpg scan_box=768,295,880,363 size=700x425
2026-12-03 14:08:44 UTC  CROP  P04 P04_c01.jpg scan_box=285,375,380,439 size=700x472
2026-12-03 14:08:44 UTC  CROP  P05 P05_c01.jpg scan_box=403,353,680,445 size=700x232
2026-12-03 14:08:44 UTC  CROP  P06 P06_c01.jpg scan_box=1090,427,1355,491 size=700x169
2026-12-03 14:08:44 UTC  CROP  P07 P07_c01.jpg scan_box=998,491,1270,576 size=700x219
2026-12-03 14:08:44 UTC  CROP  P08 P08_c01.jpg scan_box=483,583,803,657 size=700x162
2026-12-03 14:08:45 UTC  CROP  P09 P09_c01.jpg scan_box=777,572,1163,654 size=700x149
2026-12-03 14:08:45 UTC  CROP  P10 P10_c01.jpg scan_box=1230,564,1471,628 size=700x186
2026-12-03 14:08:45 UTC  CROP  P11 P11_c01.jpg scan_box=482,730,588,814 size=700x555
2026-12-03 14:08:45 UTC  CROP  P12 P12_c01.jpg scan_box=1033,717,1213,822 size=700x408
2026-12-03 14:08:45 UTC  CROP  P13 P13_c01.jpg scan_box=750,814,1076,887 size=700x157
2026-12-03 14:10:11 UTC  READINGS  places=13 letters=25 seen_sha256=a1cca324c5afc73cbe8a6d4246ced33c4c43ff2c9e0b86895acf1fcff8ab9edb
2026-12-03 14:12:54 UTC  APPLY  places=13 changed=4 page_sha256=c2ae47bd73715256f7b3626f124ed10852dfd5167ca8fde63b4b81fc917e4b3a answers_sha256=9c6348139371131e8b7aaa2b4ef69426e118b823d465a9e8453479de0d9e6808 unknown_commands=0
2026-12-03 14:12:54 UTC  DONE  all conditions hold
```
