# How the run worked: N34_09_34_096

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_09_34_096

Page: cote 34, scan 96. Written by tools/done.py from out/progress.log, 2026-12-01 18:02:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 5 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 17:41:12 UTC  PLACES  places=5 pictures=4 his=0 placed_by_map=5
2026-12-01 17:41:51 UTC  CROP  P01 P01_c01.jpg scan_box=464,56,574,139 size=700x528
2026-12-01 17:41:56 UTC  CROP  P03 P03_c01.jpg scan_box=567,231,663,317 size=700x627
2026-12-01 17:41:59 UTC  CROP  P04 P04_c01.jpg scan_box=850,204,952,254 size=700x343
2026-12-01 17:42:03 UTC  CROP  P09 P09_c01.jpg scan_box=1006,643,1334,776 size=700x284
2026-12-01 17:42:06 UTC  CROP  P15 P15_c01.jpg scan_box=1510,949,1609,1033 size=700x594
2026-12-01 17:43:06 UTC  READINGS  places=5 letters=9 seen_sha256=18bfa00904fe97d1ec1a9b3283cd69340db3e218db2f1899fd84aca2f72b6dcb
2026-12-01 17:43:59 UTC  APPLY  places=5 changed=3 page_sha256=5d4cdcd5fb9393285d8549a78dd04b0c42033451fd083f46eaa4b06964a633ed answers_sha256=d0f0733c28fff8b38edf9f46b4de04ab1eb033388ea6540b26723dd18e917aff unknown_commands=0
2026-12-01 17:44:02 UTC  DONE  all conditions hold
2026-12-01 18:02:30 UTC  DONE  all conditions hold
```
