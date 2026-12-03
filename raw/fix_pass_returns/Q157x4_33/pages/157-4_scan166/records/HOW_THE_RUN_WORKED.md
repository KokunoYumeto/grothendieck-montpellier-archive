# How the run worked: Q157x4_33_157-4_166

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_33_157-4_166

Page: cote 157-4, scan 166. Written by tools/done.py from out/progress.log, 2026-12-03 16:03:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:36:43 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=23
2026-12-03 15:37:28 UTC  CROP  P01 P01_c01.jpg scan_box=925,144,1022,227 size=700x599
2026-12-03 15:37:28 UTC  CROP  P03 P03_c01.jpg scan_box=1282,156,1421,230 size=700x373
2026-12-03 15:37:28 UTC  CROP  P07 P07_c01.jpg scan_box=1240,471,1401,556 size=700x370
2026-12-03 15:37:29 UTC  CROP  P08 P08_c01.jpg scan_box=663,668,862,752 size=700x295
2026-12-03 15:37:29 UTC  CROP  P09 P09_c01.jpg scan_box=240,893,372,980 size=700x461
2026-12-03 15:37:29 UTC  CROP  P11 P11_c01.jpg scan_box=309,1330,424,1413 size=700x505
2026-12-03 15:37:30 UTC  CROP  P13 P13_c01.jpg scan_box=1341,1235,1492,1316 size=700x375
2026-12-03 15:37:30 UTC  CROP  P16 P16_c01.jpg scan_box=575,1854,700,1993 size=629x700
2026-12-03 15:37:30 UTC  CROP  P21 P21_c01.jpg scan_box=312,1963,936,2092 size=700x145
2026-12-03 15:37:30 UTC  CROP  P23 P23_c01.jpg scan_box=682,2198,1081,2314 size=700x204
2026-12-03 15:37:31 UTC  CROP  P23 P23_c02.jpg scan_box=1120,2172,1664,2304 size=700x170
2026-12-03 15:38:24 UTC  CROP  P21 P21_c02.jpg scan_box=964,1870,1641,2029 size=700x164
2026-12-03 15:38:45 UTC  READINGS  places=10 letters=10 seen_sha256=30174afe0e7c893df16b2df323fc05b66958a5d2aa8d992399f3afad62cb8654
2026-12-03 15:40:30 UTC  CROP  X01 X01_c01.jpg scan_box=703,1303,792,1382 size=700x621 on=G03
2026-12-03 15:41:14 UTC  APPLY  places=10 changed=9 page_sha256=ad589c2c8009044741e0c12d7d38e11eef089833247299f95f5bab4e22514660 answers_sha256=17f37d77f4e9fed419785be9d2a00bde60f9effbb473eeab81c0f248b6e3aeec unknown_commands=0
2026-12-03 15:41:14 UTC  DONE  all conditions hold
2026-12-03 16:03:01 UTC  DONE  all conditions hold
```
