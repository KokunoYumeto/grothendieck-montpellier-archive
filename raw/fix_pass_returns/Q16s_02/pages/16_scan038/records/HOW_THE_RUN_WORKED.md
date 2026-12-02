# How the run worked: Q16s_02_16_038

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q16s_02_16_038

Page: cote 16, scan 38. Written by tools/done.py from out/progress.log, 2026-12-02 16:33:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 6.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 16:04:16 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=20
2026-12-02 16:23:36 UTC  CROP  P03 P03_c01.jpg scan_box=1047,158,1257,262 size=700x347
2026-12-02 16:23:36 UTC  CROP  P04 P04_c01.jpg scan_box=976,301,1217,421 size=700x349
2026-12-02 16:23:36 UTC  CROP  P04 P04_c02.jpg scan_box=1453,309,1660,414 size=700x355
2026-12-02 16:23:36 UTC  CROP  P05 P05_c01.jpg scan_box=1170,474,1484,595 size=700x270
2026-12-02 16:23:36 UTC  CROP  P13 P13_c01.jpg scan_box=276,931,595,1040 size=700x239
2026-12-02 16:23:36 UTC  CROP  P13 P13_c02.jpg scan_box=860,922,1131,1021 size=700x256
2026-12-02 16:23:37 UTC  CROP  P14 P14_c01.jpg scan_box=1175,921,1344,976 size=700x228
2026-12-02 16:23:37 UTC  CROP  P16 P16_c01.jpg scan_box=1179,1030,1527,1198 size=700x338
2026-12-02 16:23:37 UTC  CROP  P17 P17_c01.jpg scan_box=352,1239,745,1348 size=700x194
2026-12-02 16:23:37 UTC  CROP  P19 P19_c01.jpg scan_box=1170,1750,1590,1865 size=700x192 on=G05
2026-12-02 16:23:37 UTC  CROP  P19 P19_c02.jpg scan_box=450,1882,862,1969 size=700x148 on=G05
2026-12-02 16:24:19 UTC  CROP  P08 P08_c01.jpg scan_box=1169,671,1529,818 size=700x286 on=G02
2026-12-02 16:24:19 UTC  CROP  P20 P20_c01.jpg scan_box=453,2108,879,2202 size=700x154 on=G05
2026-12-02 16:25:02 UTC  READINGS  places=8 letters=8 seen_sha256=e1c91b8aea3404b2b3d70bf35f8e815f7885460c624aa2cba4401be3b37d18bb
2026-12-02 16:30:01 UTC  APPLY  places=8 changed=2 page_sha256=735ea1f99385615fba8fc32c574184fcdb5f1f5d2f6f43a27d611b784b6934d1 answers_sha256=383907f46dc726d0179f7b84a6d0e5bdbd3801fd196ed4daff086d8ab70ac63e unknown_commands=0
2026-12-02 16:30:01 UTC  DONE  all conditions hold
2026-12-02 16:33:01 UTC  DONE  all conditions hold
```
