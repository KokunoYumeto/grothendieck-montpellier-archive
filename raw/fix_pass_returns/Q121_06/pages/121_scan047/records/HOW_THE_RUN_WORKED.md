# How the run worked: Q121_06_121_047

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q121_06_121_047

Page: cote 121, scan 47. Written by tools/done.py from out/progress.log, 2026-12-02 09:39:23 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:54:26 UTC  PLACES  places=4 pictures=3 his=0 placed_by_map=4
2026-12-02 08:55:42 UTC  CROP  P01 P01_c01.jpg scan_box=240,180,533,309 size=700x308 on=page.jpg
2026-12-02 08:55:42 UTC  CROP  P02 P02_c01.jpg scan_box=494,383,599,476 size=700x620
2026-12-02 08:55:42 UTC  CROP  P02 P02_c02.jpg scan_box=1096,325,1253,416 size=700x406
2026-12-02 08:55:43 UTC  CROP  P03 P03_c01.jpg scan_box=455,621,734,739 size=700x296
2026-12-02 08:55:43 UTC  CROP  P03 P03_c02.jpg scan_box=819,766,1093,840 size=700x189
2026-12-02 08:55:43 UTC  CROP  P03 P03_c03.jpg scan_box=827,920,1152,1003 size=700x179
2026-12-02 08:55:43 UTC  CROP  P04 P04_c01.jpg scan_box=367,1135,681,1212 size=700x172
2026-12-02 08:55:43 UTC  CROP  P04 P04_c02.jpg scan_box=709,1530,978,1731 size=700x523 on=page.jpg
2026-12-02 08:57:06 UTC  READINGS  places=4 letters=8 seen_sha256=3e03eeade03150d02b995c434beeb7eca6c772a1ca58705c6e2fbe5abedbf490
2026-12-02 08:59:24 UTC  APPLY  places=4 changed=2 page_sha256=751429c28064ab4d33b0c07fa5ce8ce42645d3a498f2231164f76c481a7d7c8e answers_sha256=118d0077a9ae4c778fab909ee02312874438d9b5891f3f78f98bfcaa1f5480dd unknown_commands=0
2026-12-02 08:59:24 UTC  DONE  all conditions hold
2026-12-02 09:39:23 UTC  DONE  all conditions hold
```
