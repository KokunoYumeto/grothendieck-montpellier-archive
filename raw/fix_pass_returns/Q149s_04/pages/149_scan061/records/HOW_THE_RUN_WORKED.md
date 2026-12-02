# How the run worked: Q149s_04_149_061

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q149s_04_149_061

Page: cote 149, scan 61. Written by tools/done.py from out/progress.log, 2026-12-02 15:57:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 3 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 2 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:54:14 UTC  PLACES  places=6 pictures=5 his=0 placed_by_map=12
2026-12-02 15:55:07 UTC  CROP  P01 P01_c01.jpg scan_box=891,181,985,234 size=700x395
2026-12-02 15:55:07 UTC  CROP  P05 P05_c01.jpg scan_box=317,606,610,794 size=700x449
2026-12-02 15:55:07 UTC  CROP  P06 P06_c01.jpg scan_box=1138,616,1235,688 size=700x520
2026-12-02 15:55:08 UTC  CROP  P09 P09_c01.jpg scan_box=974,1342,1227,1443 size=700x279
2026-12-02 15:55:08 UTC  CROP  P10 P10_c01.jpg scan_box=451,1973,565,2028 size=700x338
2026-12-02 15:55:08 UTC  CROP  P08 P08_c01.jpg scan_box=515,1197,665,1306 size=700x509 on=G03
2026-12-02 15:55:08 UTC  CROP  P07 P07_c01.jpg scan_box=1429,717,1563,816 size=700x517 on=G02
2026-12-02 15:55:08 UTC  CROP  P11 P11_c01.jpg scan_box=1462,1916,1555,1991 size=700x565 on=G04
2026-12-02 15:56:00 UTC  READINGS  places=6 letters=8 seen_sha256=01d3ad3f8774ca94d957c165bf877527befc743ea6efe7d0dff6b4c853ffc987
2026-12-02 15:57:03 UTC  APPLY  places=6 changed=3 page_sha256=efb82f7fed45c5db92d6934f602ccdef9cd5cf4ecb63efc3314b8f5f6cd8dbb5 answers_sha256=1f5eb4f473b20e241f5fd8cf98494c86022f8c3910f8faaa814f8a8199fae98b unknown_commands=0
2026-12-02 15:57:03 UTC  DONE  all conditions hold
```
