# How the run worked: Q156x6_11_156-6_087

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x6_11_156-6_087

Page: cote 156-6, scan 87. Written by tools/done.py from out/progress.log, 2026-12-03 14:36:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 1 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 11 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:31:43 UTC  PLACES  places=16 pictures=4 his=1 placed_by_map=21
2026-12-03 14:33:01 UTC  CROP  P01 P01_c01.jpg scan_box=704,188,782,273 size=642x700
2026-12-03 14:33:01 UTC  CROP  P03 P03_c01.jpg scan_box=1037,265,1142,354 size=700x593
2026-12-03 14:33:01 UTC  CROP  P03 P03_c02.jpg scan_box=1294,266,1589,372 size=700x252
2026-12-03 14:33:02 UTC  CROP  P04 P04_c01.jpg scan_box=306,383,497,481 size=700x359
2026-12-03 14:33:02 UTC  CROP  P06 P06_c01.jpg scan_box=635,483,855,582 size=700x315
2026-12-03 14:33:02 UTC  CROP  P09 P09_c01.jpg scan_box=1487,588,1623,697 size=700x561
2026-12-03 14:33:02 UTC  CROP  P10 P10_c01.jpg scan_box=1231,712,1630,786 size=700x130
2026-12-03 14:33:02 UTC  CROP  P11 P11_c01.jpg scan_box=814,891,1059,1074 size=700x523
2026-12-03 14:33:02 UTC  CROP  P13 P13_c01.jpg scan_box=778,1126,999,1205 size=700x250
2026-12-03 14:33:03 UTC  CROP  P15 P15_c01.jpg scan_box=646,1476,947,1554 size=700x181
2026-12-03 14:33:03 UTC  CROP  P17 P17_c01.jpg scan_box=684,1809,831,1883 size=700x352
2026-12-03 14:33:03 UTC  CROP  P18 P18_c01.jpg scan_box=1295,1735,1381,1798 size=700x513
2026-12-03 14:33:03 UTC  CROP  P19 P19_c01.jpg scan_box=696,1876,1030,1962 size=700x180
2026-12-03 14:33:03 UTC  CROP  P20 P20_c01.jpg scan_box=1137,2055,1224,2129 size=700x595
2026-12-03 14:33:03 UTC  CROP  P21 P21_c01.jpg scan_box=1222,2139,1413,2195 size=700x205
2026-12-03 14:33:04 UTC  CROP  P22 P22_c01.jpg scan_box=43,856,327,1152 size=672x700 on=page.jpg
2026-12-03 14:33:04 UTC  CROP  P23 P23_c01.jpg scan_box=267,892,422,1247 size=306x700 on=page.jpg
2026-12-03 14:33:04 UTC  CROP  P08 P08_c01.jpg scan_box=1289,584,1473,672 size=700x335
2026-12-03 14:34:38 UTC  READINGS  places=16 letters=29 seen_sha256=9332361d35658248f1c9001e0ad8646879f515172d306579acc76b69966c2675
2026-12-03 14:35:33 UTC  CROP  X01 X01_c01.jpg scan_box=614,1565,902,1668 size=700x250 on=G03
2026-12-03 14:36:26 UTC  APPLY  places=16 changed=11 page_sha256=bb33c514a9937d00d750ce26dd6a33ccf521e986be81c818bf40a50581d376ad answers_sha256=d2e177a39c937de2d30f873b25c60bc8097550d27b7e6294ec5fd7f1283e19d4 unknown_commands=0
2026-12-03 14:36:26 UTC  DONE  all conditions hold
```
