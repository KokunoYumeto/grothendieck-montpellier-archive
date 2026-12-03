# How the run worked: Q157x2_50_157-2_252

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_50_157-2_252

Page: cote 157-2, scan 252. Written by tools/done.py from out/progress.log, 2026-12-03 16:02:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 3 |
| low | 4 |
| medium | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:52:40 UTC  PLACES  places=8 pictures=3 his=0 placed_by_map=22
2026-12-03 15:53:40 UTC  CROP  P02 P02_c01.jpg scan_box=1353,229,1478,305 size=700x426
2026-12-03 15:53:40 UTC  CROP  P02 P02_c02.jpg scan_box=1373,297,1502,363 size=700x358
2026-12-03 15:53:41 UTC  CROP  P03 P03_c01.jpg scan_box=327,608,653,714 size=700x228
2026-12-03 15:53:41 UTC  CROP  P03 P03_c02.jpg scan_box=937,521,1191,705 size=700x507
2026-12-03 15:53:41 UTC  CROP  P06 P06_c01.jpg scan_box=1150,921,1238,1027 size=581x700
2026-12-03 15:53:41 UTC  CROP  P08 P08_c01.jpg scan_box=1483,1038,1584,1133 size=700x658
2026-12-03 15:53:41 UTC  CROP  P12 P12_c01.jpg scan_box=1180,1608,1337,1727 size=700x531
2026-12-03 15:53:42 UTC  CROP  P15 P15_c01.jpg scan_box=932,1698,1052,1791 size=700x542
2026-12-03 15:53:42 UTC  CROP  P17 P17_c01.jpg scan_box=541,1860,864,1984 size=700x269
2026-12-03 15:53:42 UTC  CROP  P19 P19_c01.jpg scan_box=1210,1987,1438,2101 size=700x350
2026-12-03 15:53:42 UTC  CROP  X01 X01_c01.jpg scan_box=1165,81,1248,156 size=700x633 on=G01
2026-12-03 15:55:19 UTC  READINGS  places=8 letters=8 seen_sha256=b0c3cf56d954f8f514bf699df2dea4865b337f3fbedb397c02ba5e93ad4bcfad
2026-12-03 15:59:50 UTC  CROP  X02 X02_c01.jpg scan_box=1239,1408,1568,1502 size=700x200 on=G03
2026-12-03 16:02:12 UTC  APPLY  places=8 changed=7 page_sha256=65ace1d54b399d68e1a6dab34c6f981fec785a8c301c97632d6f68315eaf6884 answers_sha256=6b078dcfbce988a9cf2abd8432c38b810f2086736a9a1e363e28cb1a9a3ba9a8 unknown_commands=0
2026-12-03 16:02:13 UTC  DONE  all conditions hold
```
