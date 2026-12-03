# How the run worked: Q157x3_07_157-3_035

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_07_157-3_035

Page: cote 157-3, scan 35. Written by tools/done.py from out/progress.log, 2026-12-03 18:27:39 UTC.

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
| mine | 5 |

| decided by | places |
|---|---|
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:24:44 UTC  PLACES  places=5 pictures=7 his=0 placed_by_map=17
2026-12-03 18:25:27 UTC  CROP  P01 P01_c01.jpg scan_box=798,54,1012,180 size=700x412
2026-12-03 18:25:27 UTC  CROP  P02 P02_c01.jpg scan_box=1366,89,1525,165 size=700x335
2026-12-03 18:25:27 UTC  CROP  P04 P04_c01.jpg scan_box=528,419,669,485 size=700x328
2026-12-03 18:25:27 UTC  CROP  P04 P04_c02.jpg scan_box=383,425,716,556 size=700x275
2026-12-03 18:25:28 UTC  CROP  P12 P12_c01.jpg scan_box=1472,1416,1676,1518 size=700x350
2026-12-03 18:25:28 UTC  CROP  P18 P18_c01.jpg scan_box=11,1859,450,2325 size=659x700 on=page
2026-12-03 18:25:28 UTC  CROP  P18 P18_c02.jpg scan_box=286,1692,729,2130 size=700x692 on=page
2026-12-03 18:26:04 UTC  READINGS  places=5 letters=5 seen_sha256=e8fad7476204ec731f85cf547cf5664e2f059ba8f3413d6f56d986516288c426
2026-12-03 18:26:59 UTC  CROP  X01 X01_c01.jpg scan_box=644,1805,1008,1887 size=700x158 on=G05
2026-12-03 18:27:38 UTC  APPLY  places=5 changed=6 page_sha256=2369b4a7695c8cd3f0e39c5f03ec1c1ea9115611943d33633580b3f258f2c219 answers_sha256=20626701e1c87cf8742ffa39cae80e7cb4f8b0821754ca13b3a1513637e5321c unknown_commands=0
2026-12-03 18:27:39 UTC  DONE  all conditions hold
```
