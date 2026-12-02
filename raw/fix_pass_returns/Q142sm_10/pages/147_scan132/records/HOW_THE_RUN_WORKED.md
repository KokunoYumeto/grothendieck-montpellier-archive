# How the run worked: Q142sm_10_147_132

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q142sm_10_147_132

Page: cote 147, scan 132. Written by tools/done.py from out/progress.log, 2026-12-02 16:06:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:59:25 UTC  PLACES  places=5 pictures=4 his=0 placed_by_map=12
2026-12-02 16:01:07 UTC  CROP  P05 P05_c01.jpg scan_box=941,557,1356,685 size=700x216
2026-12-02 16:01:07 UTC  CROP  P07 P07_c01.jpg scan_box=1455,792,1666,895 size=700x342 on=G03
2026-12-02 16:01:08 UTC  CROP  P10 P10_c01.jpg scan_box=518,1733,634,1782 size=700x296
2026-12-02 16:01:08 UTC  CROP  P13 P13_c01.jpg scan_box=1228,935,1681,1267 size=700x513 on=page.jpg
2026-12-02 16:01:08 UTC  CROP  P13 P13_c02.jpg scan_box=1208,1179,1685,1503 size=700x475 on=page.jpg
2026-12-02 16:01:09 UTC  CROP  X01 X01_c01.jpg scan_box=474,995,1031,1246 size=700x315 on=G03
2026-12-02 16:02:21 UTC  CROP  P13 P13_c03.jpg scan_box=1348,999,1669,1124 size=700x273 on=page.jpg
2026-12-02 16:02:21 UTC  CROP  P13 P13_c04.jpg scan_box=1412,1287,1677,1427 size=700x370 on=page.jpg
2026-12-02 16:02:22 UTC  CROP  P15 P15_c01.jpg scan_box=4,2267,132,2359 size=700x503 on=page.jpg
2026-12-02 16:03:35 UTC  READINGS  places=5 letters=7 seen_sha256=02539ced570b908ed6cd776c2b214ca6fdbb54eb63cb1a2d6cd32df7da37b755
2026-12-02 16:06:16 UTC  APPLY  places=5 changed=4 page_sha256=75845bfe911055f3ca9c3bd804b20fa4952288024bd44135857febe702a9c8cf answers_sha256=9ddab7efb9b6f2e6b226bbf740984e2c269b08402de3f8cb6b6eeefd99a1511a unknown_commands=0
2026-12-02 16:06:17 UTC  DONE  all conditions hold
```
