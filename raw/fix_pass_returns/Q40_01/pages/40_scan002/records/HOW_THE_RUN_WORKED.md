# How the run worked: Q40_01_40_002

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q40_01_40_002

Page: cote 40, scan 2. Written by tools/done.py from out/progress.log, 2026-12-02 13:01:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 5.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:29:42 UTC  PLACES  places=11 pictures=6 his=0 placed_by_map=12
2026-12-02 12:31:12 UTC  CROP  P01 P01_c01.jpg scan_box=1517,252,1680,325 size=700x313
2026-12-02 12:31:12 UTC  CROP  P02 P02_c01.jpg scan_box=944,415,1098,486 size=700x323
2026-12-02 12:31:12 UTC  CROP  P03 P03_c01.jpg scan_box=1261,568,1483,684 size=700x366
2026-12-02 12:31:12 UTC  CROP  P04 P04_c01.jpg scan_box=369,718,575,787 size=700x234
2026-12-02 12:31:12 UTC  CROP  P05 P05_c01.jpg scan_box=669,776,881,857 size=700x267
2026-12-02 12:31:12 UTC  CROP  P06 P06_c01.jpg scan_box=399,1082,579,1149 size=700x261
2026-12-02 12:31:13 UTC  CROP  P07 P07_c01.jpg scan_box=767,1180,930,1255 size=700x322
2026-12-02 12:31:13 UTC  CROP  P08 P08_c01.jpg scan_box=391,1297,570,1374 size=700x301
2026-12-02 12:31:13 UTC  CROP  P10 P10_c01.jpg scan_box=575,1599,698,1686 size=700x495
2026-12-02 12:31:13 UTC  CROP  P10 P10_c02.jpg scan_box=1157,1599,1542,1697 size=700x178
2026-12-02 12:31:13 UTC  CROP  P11 P11_c01.jpg scan_box=1355,1771,1509,1861 size=700x409
2026-12-02 12:31:14 UTC  CROP  P12 P12_c01.jpg scan_box=1018,1972,1712,2190 size=700x220 on=page.jpg
2026-12-02 12:31:14 UTC  CROP  P13 P13_c01.jpg scan_box=19,138,396,757 size=426x700 on=page.jpg
2026-12-02 12:32:30 UTC  READINGS  places=11 letters=20 seen_sha256=23105b79074fa0ff08e7bc75d2c9a0067d6167b62342e99b0280c0e7dc0d0857
2026-12-02 12:33:39 UTC  CROP  X01 X01_c01.jpg scan_box=1214,1756,1338,1832 size=700x429 on=G06
2026-12-02 12:35:04 UTC  APPLY  places=11 changed=5 page_sha256=512507ace11f4a733c7eaa6db5375d1396edca67d700543cd9effef4f63bdc0d answers_sha256=88525d65452a27e6c4a162668e28d6ef01c0a1a10aa038c4bcfd228df8293a1f unknown_commands=0
2026-12-02 12:35:04 UTC  DONE  all conditions hold
2026-12-02 13:01:56 UTC  DONE  all conditions hold
```
