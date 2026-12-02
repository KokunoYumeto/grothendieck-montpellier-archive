# How the run worked: Q126_04_126_021

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q126_04_126_021

Page: cote 126, scan 21. Written by tools/done.py from out/progress.log, 2026-12-02 13:02:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:32:34 UTC  PLACES  places=5 pictures=1 his=0 placed_by_map=10
2026-12-02 12:33:07 UTC  CROP  P03 P03_c01.jpg scan_box=519,184,619,255 size=700x497
2026-12-02 12:33:07 UTC  CROP  P06 P06_c01.jpg scan_box=431,305,639,374 size=700x232
2026-12-02 12:33:07 UTC  CROP  P08 P08_c01.jpg scan_box=547,509,666,593 size=700x494
2026-12-02 12:33:07 UTC  CROP  P08 P08_c02.jpg scan_box=747,494,1060,597 size=700x230
2026-12-02 12:33:08 UTC  CROP  P09 P09_c01.jpg scan_box=1239,498,1564,599 size=700x218
2026-12-02 12:33:08 UTC  CROP  P10 P10_c01.jpg scan_box=287,616,731,729 size=700x178
2026-12-02 12:33:08 UTC  CROP  P10 P10_c02.jpg scan_box=677,665,1064,1296 size=429x700 on=page.jpg
2026-12-02 12:33:47 UTC  READINGS  places=5 letters=10 seen_sha256=f9bde0c851740fdd093443058f6ecc78a85e9dc08ca6ebc3c0a6d60e89e5a572
2026-12-02 12:34:08 UTC  CROP  X01 X01_c01.jpg scan_box=280,390,607,494 size=700x223 on=G01
2026-12-02 12:36:04 UTC  APPLY  places=5 changed=2 page_sha256=e1444d234933a2bcb155dfbf35698d69452f35e329ad4c73f506aaedcb040a3c answers_sha256=8eb85a67438ab2ed5cdf238297756ace4e90208dc6914044b2af077be00f18ad unknown_commands=0
2026-12-02 12:36:04 UTC  DONE  all conditions hold
2026-12-02 13:02:02 UTC  DONE  all conditions hold
```
