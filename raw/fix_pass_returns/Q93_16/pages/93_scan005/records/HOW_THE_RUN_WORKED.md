# How the run worked: Q93_16_93_005

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_16_93_005

Page: cote 93, scan 5. Written by tools/done.py from out/progress.log, 2026-12-03 08:26:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 3 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 3 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

3 places listed.

| by choice | places |
|---|---|
| mine | 1 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 1 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:22:32 UTC  PLACES  places=3 pictures=5 his=0 placed_by_map=15
2026-12-03 08:23:44 UTC  CROP  P09 P09_c01.jpg scan_box=850,1547,893,1613 size=456x700
2026-12-03 08:23:44 UTC  CROP  P14 P14_c01.jpg scan_box=305,1906,432,1975 size=700x380
2026-12-03 08:23:44 UTC  CROP  P15 P15_c01.jpg scan_box=586,1902,634,1965 size=533x700
2026-12-03 08:24:22 UTC  READINGS  places=3 letters=3 seen_sha256=63501a1d3c360ef69865e074c721d4f87159d92124754943fa754bbc637831e8
2026-12-03 08:25:05 UTC  CROP  P10 P10_c01.jpg scan_box=443,1614,542,1678 size=700x453 on=G04
2026-12-03 08:25:06 UTC  CROP  X01 X01_c01.jpg scan_box=81,2079,197,2157 size=700x471 on=page.jpg
2026-12-03 08:26:34 UTC  APPLY  places=3 changed=1 page_sha256=ae352e37ac025d98dd747cb87f45a127d1ae47b24f31efa19267b5f6f1b75507 answers_sha256=644884b177a0d3c4f8d16169404e5941a2951463e1400d0a3acebb8282b3d501 unknown_commands=0
2026-12-03 08:26:34 UTC  DONE  all conditions hold
```
