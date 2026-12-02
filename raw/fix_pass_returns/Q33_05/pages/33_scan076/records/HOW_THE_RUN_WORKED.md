# How the run worked: Q33_05_33_076

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q33_05_33_076

Page: cote 33, scan 76. Written by tools/done.py from out/progress.log, 2026-12-02 13:05:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:40:20 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=10
2026-12-02 12:41:44 UTC  CROP  P01 P01_c01.jpg scan_box=377,60,852,152 size=700x136
2026-12-02 12:41:45 UTC  CROP  P02 P02_c01.jpg scan_box=736,360,995,464 size=700x281
2026-12-02 12:41:45 UTC  CROP  P03 P03_c01.jpg scan_box=521,569,808,699 size=700x317
2026-12-02 12:41:45 UTC  CROP  P03 P03_c02.jpg scan_box=913,538,1275,621 size=700x160
2026-12-02 12:41:46 UTC  CROP  P03 P03_c03.jpg scan_box=1107,616,1268,732 size=700x504
2026-12-02 12:41:46 UTC  CROP  P06 P06_c01.jpg scan_box=470,1224,883,1361 size=700x232
2026-12-02 12:41:46 UTC  CROP  P07 P07_c01.jpg scan_box=535,1353,828,1473 size=700x287
2026-12-02 12:41:46 UTC  CROP  P08 P08_c01.jpg scan_box=415,1477,849,1610 size=700x215
2026-12-02 12:41:46 UTC  CROP  P10 P10_c01.jpg scan_box=1131,1655,1567,1807 size=700x244 on=page.jpg
2026-12-02 12:41:47 UTC  CROP  P10 P10_c02.jpg scan_box=927,1969,1226,2132 size=700x382 on=page.jpg
2026-12-02 12:41:47 UTC  CROP  P12 P12_c01.jpg scan_box=143,170,299,466 size=369x700 on=page.jpg
2026-12-02 12:42:33 UTC  READINGS  places=8 letters=15 seen_sha256=6fc346c4caaeef1b1fcf12cefe09e008a41f4bf00c8e798c397ac264e5fb0656
2026-12-02 12:43:34 UTC  CROP  P07 P07_c02.jpg scan_box=986,1384,1118,1440 size=700x297
2026-12-02 12:43:34 UTC  CROP  P12 P12_c02.jpg scan_box=80,1915,489,1997 size=700x140 on=G05
2026-12-02 12:44:37 UTC  APPLY  places=8 changed=6 page_sha256=2242ddbbc28c2fb902f8cf7b09529a38acdb518fd9cced637cb4dee58a6baa13 answers_sha256=a28e4e7b18ec354bca60327bf68d9d801bf1c79c1176133a37ea77f48d4f6aea unknown_commands=0
2026-12-02 12:44:37 UTC  DONE  all conditions hold
2026-12-02 13:05:28 UTC  DONE  all conditions hold
```
