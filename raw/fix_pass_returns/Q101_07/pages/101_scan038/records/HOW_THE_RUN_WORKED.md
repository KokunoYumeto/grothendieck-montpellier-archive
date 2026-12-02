# How the run worked: Q101_07_101_038

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q101_07_101_038

Page: cote 101, scan 38. Written by tools/done.py from out/progress.log, 2026-12-02 09:54:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 1 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:17:52 UTC  PLACES  places=8 pictures=2 his=0 placed_by_map=15
2026-12-02 09:18:20 UTC  CROP  P05 P05_c01.jpg scan_box=1322,270,1717,339 size=700x122
2026-12-02 09:18:21 UTC  CROP  P07 P07_c01.jpg scan_box=289,405,547,449 size=700x119
2026-12-02 09:18:21 UTC  CROP  P09 P09_c01.jpg scan_box=552,441,765,488 size=700x154
2026-12-02 09:18:21 UTC  CROP  P10 P10_c01.jpg scan_box=1608,399,1716,475 size=700x493
2026-12-02 09:18:21 UTC  CROP  P12 P12_c01.jpg scan_box=1051,600,1334,656 size=700x139
2026-12-02 09:18:21 UTC  CROP  P13 P13_c01.jpg scan_box=399,684,480,741 size=700x493
2026-12-02 09:18:21 UTC  CROP  P14 P14_c01.jpg scan_box=694,736,777,799 size=700x531
2026-12-02 09:18:21 UTC  CROP  P16 P16_c01.jpg scan_box=1336,273,1717,337 size=700x118 on=G01
2026-12-02 09:18:45 UTC  READINGS  places=8 letters=15 seen_sha256=312eab17b5330b4005b47408ca6a6c0f77d06c8745d02a062fb02d325e6b9863
2026-12-02 09:19:14 UTC  CROP  P07 P07_c02.jpg scan_box=1608,342,1713,405 size=700x420
2026-12-02 09:19:56 UTC  APPLY  places=8 changed=1 page_sha256=f1c0461f29179f05a0fa22cb0a9b7854606b8a58071a5aa395ad8053136d9c00 answers_sha256=83cda4642ee6a31f10cb8d7ed82401caab0bdac4c89196438a72a874be1105d3 unknown_commands=0
2026-12-02 09:19:56 UTC  DONE  all conditions hold
2026-12-02 09:54:50 UTC  DONE  all conditions hold
```
