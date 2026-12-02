# How the run worked: P79_11_79_175

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_11_79_175

Page: cote 79, scan 175. Written by tools/done.py from out/progress.log, 2026-12-02 08:34:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| PAGE | 2 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-01 18:42:55 UTC  PLACES  places=9 pictures=3 his=0 placed_by_map=26
2026-12-02 07:57:43 UTC  CROP  P01 P01_c01.jpg scan_box=347,77,538,141 size=700x235
2026-12-02 07:57:43 UTC  CROP  P02 P02_c01.jpg scan_box=816,183,916,275 size=700x644
2026-12-02 07:57:43 UTC  CROP  P02 P02_c02.jpg scan_box=1023,276,1221,342 size=700x233
2026-12-02 07:57:44 UTC  CROP  P03 P03_c01.jpg scan_box=175,970,312,1060 size=700x460
2026-12-02 07:57:44 UTC  CROP  P13 P13_c01.jpg scan_box=765,1329,1019,1427 size=700x270
2026-12-02 07:57:44 UTC  CROP  P21 P21_c01.jpg scan_box=1417,1665,1659,1799 size=700x388
2026-12-02 07:57:44 UTC  CROP  P23 P23_c01.jpg scan_box=1168,1775,1371,1880 size=700x362
2026-12-02 07:57:44 UTC  CROP  P24 P24_c01.jpg scan_box=1348,1754,1650,1865 size=700x257
2026-12-02 07:57:44 UTC  CROP  P26 P26_c01.jpg scan_box=1459,1880,1657,1973 size=700x329
2026-12-02 07:57:45 UTC  CROP  P27 P27_c01.jpg scan_box=25,1236,568,1465 size=700x295 on=G03
2026-12-02 07:57:45 UTC  CROP  P27 P27_c02.jpg scan_box=22,1449,556,1729 size=700x367 on=G03
2026-12-02 07:59:00 UTC  CROP  P21 P21_c02.jpg scan_box=1273,1632,1659,1734 size=700x185
2026-12-02 07:59:48 UTC  READINGS  places=9 letters=18 seen_sha256=a059a131780625fcbad747b2fc12419b2848fa3d2182af1f55dd1b0f092cd7f6
2026-12-02 08:03:22 UTC  APPLY  places=9 changed=6 page_sha256=241f6b1e1da2c0f1143c2ff26c40ebeb10fd748148d933f95972458adae8d7a0 answers_sha256=c3975ba773e706471aa11b9985f06943be111549851d21dd14ddde96e40c7b8a unknown_commands=0
2026-12-02 08:03:22 UTC  DONE-NOT-YET  1 missing
2026-12-02 08:04:13 UTC  CROP  X01 X01_c01.jpg scan_box=1104,1732,1218,1804 size=700x442 on=G03
2026-12-02 08:04:45 UTC  APPLY  places=9 changed=6 page_sha256=241f6b1e1da2c0f1143c2ff26c40ebeb10fd748148d933f95972458adae8d7a0 answers_sha256=c3975ba773e706471aa11b9985f06943be111549851d21dd14ddde96e40c7b8a unknown_commands=0
2026-12-02 08:04:45 UTC  DONE  all conditions hold
2026-12-02 08:29:10 UTC  APPLY  places=9 changed=6 page_sha256=241f6b1e1da2c0f1143c2ff26c40ebeb10fd748148d933f95972458adae8d7a0 answers_sha256=4c96dc559cc98288494a5731575452cad775f3149a3ec45b54498e38a7cc96ab unknown_commands=0
2026-12-02 08:29:11 UTC  DONE  all conditions hold
2026-12-02 08:33:08 UTC  DONE  all conditions hold
2026-12-02 08:34:59 UTC  DONE  all conditions hold
```
