# How the run worked: Q153_01_153_003

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q153_01_153_003

Page: cote 153, scan 3. Written by tools/done.py from out/progress.log, 2026-12-03 11:55:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 4 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 11 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:52:54 UTC  PLACES  places=11 pictures=1 his=0 placed_by_map=16
2026-12-03 11:53:24 UTC  CROP  P01 P01_c01.jpg scan_box=1330,134,1673,265 size=700x267 on=page.jpg
2026-12-03 11:53:24 UTC  CROP  P01 P01_c02.jpg scan_box=1553,129,2120,275 size=700x180 on=page.jpg
2026-12-03 11:53:24 UTC  CROP  P02 P02_c01.jpg scan_box=1621,285,2135,508 size=700x304 on=page.jpg
2026-12-03 11:53:24 UTC  CROP  P04 P04_c01.jpg scan_box=1257,684,1870,830 size=700x167 on=page.jpg
2026-12-03 11:53:25 UTC  CROP  P05 P05_c01.jpg scan_box=1621,798,2141,970 size=700x232 on=page.jpg
2026-12-03 11:53:25 UTC  CROP  P07 P07_c01.jpg scan_box=1787,933,2146,1053 size=700x234 on=page.jpg
2026-12-03 11:53:25 UTC  CROP  P09 P09_c01.jpg scan_box=1688,1032,2135,1152 size=700x188 on=page.jpg
2026-12-03 11:53:25 UTC  CROP  P11 P11_c01.jpg scan_box=1246,1281,1824,1546 size=700x321 on=page.jpg
2026-12-03 11:53:25 UTC  CROP  P11 P11_c02.jpg scan_box=1537,1385,2198,1536 size=700x160 on=page.jpg
2026-12-03 11:53:25 UTC  CROP  P13 P13_c01.jpg scan_box=1272,1810,1813,1992 size=700x235 on=page.jpg
2026-12-03 11:53:26 UTC  CROP  P13 P13_c02.jpg scan_box=1750,1774,2172,1997 size=700x370 on=page.jpg
2026-12-03 11:53:26 UTC  CROP  P14 P14_c01.jpg scan_box=1225,2000,1547,2108 size=700x235
2026-12-03 11:53:26 UTC  CROP  P15 P15_c01.jpg scan_box=1228,2115,1531,2232 size=700x270
2026-12-03 11:53:26 UTC  CROP  P16 P16_c01.jpg scan_box=1328,2333,1579,2447 size=700x318
2026-12-03 11:53:26 UTC  CROP  P16 P16_c02.jpg scan_box=1667,2343,1820,2444 size=700x462
2026-12-03 11:54:04 UTC  CROP  P09 P09_c02.jpg scan_box=1215,290,1865,597 size=700x331 on=page.jpg
2026-12-03 11:54:26 UTC  READINGS  places=11 letters=19 seen_sha256=3b7064e0e7a6925651733df98fba0790db1c14a11490477a4f7f9aec3fdf71bf
2026-12-03 11:55:48 UTC  APPLY  places=11 changed=4 page_sha256=4388a7abee6b0912beceaf0f2b8154e974c39d6635b7390726af1b6de917ad0e answers_sha256=d8fbbb68c1cf3ce30b99edc45cdb1013022ad764781393f77112c734debeb20d unknown_commands=0
2026-12-03 11:55:48 UTC  DONE  all conditions hold
```
