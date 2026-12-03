# How the run worked: Q137_08_137_036

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q137_08_137_036

Page: cote 137, scan 36. Written by tools/done.py from out/progress.log, 2026-12-03 14:41:37 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 7 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 10 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| changed, without a close-up | 2 |
| kept, on a close-up | 4 |

Changed without a close-up: X01 (none (G03 x1.00)), X02 (none (G05 x1.00)).

## The log

```
2026-12-03 14:33:09 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=14
2026-12-03 14:35:35 UTC  CROP  P01 P01_c01.jpg scan_box=403,119,795,399 size=700x500
2026-12-03 14:35:35 UTC  CROP  P01 P01_c02.jpg scan_box=710,126,1087,279 size=700x284
2026-12-03 14:35:35 UTC  CROP  P01 P01_c03.jpg scan_box=1050,106,1341,228 size=700x293 on=page.jpg
2026-12-03 14:35:35 UTC  CROP  P03 P03_c01.jpg scan_box=768,864,864,957 size=700x678
2026-12-03 14:35:35 UTC  CROP  P04 P04_c01.jpg scan_box=262,962,461,1074 size=700x394
2026-12-03 14:35:36 UTC  CROP  P05 P05_c01.jpg scan_box=426,1012,550,1098 size=700x485
2026-12-03 14:35:36 UTC  CROP  P06 P06_c01.jpg scan_box=450,1322,506,1386 size=612x700
2026-12-03 14:35:36 UTC  CROP  P07 P07_c01.jpg scan_box=799,1309,1419,1457 size=700x167 on=page.jpg
2026-12-03 14:35:36 UTC  CROP  P08 P08_c01.jpg scan_box=700,1529,926,1604 size=700x232
2026-12-03 14:35:36 UTC  CROP  P08 P08_c02.jpg scan_box=306,1608,633,1719 size=700x238
2026-12-03 14:35:36 UTC  CROP  P08 P08_c03.jpg scan_box=668,1596,1075,1703 size=700x184
2026-12-03 14:35:36 UTC  CROP  P09 P09_c01.jpg scan_box=328,1743,570,1802 size=700x171 on=G04
2026-12-03 14:35:37 UTC  CROP  P10 P10_c01.jpg scan_box=946,1724,1281,1810 size=700x180
2026-12-03 14:35:37 UTC  CROP  P11 P11_c01.jpg scan_box=1088,1811,1409,1912 size=700x220
2026-12-03 14:35:37 UTC  CROP  P12 P12_c01.jpg scan_box=629,2019,1116,2077 size=700x83
2026-12-03 14:35:37 UTC  CROP  P13 P13_c01.jpg scan_box=582,2086,1081,2162 size=700x107
2026-12-03 14:35:37 UTC  CROP  P14 P14_c01.jpg scan_box=511,2152,614,2211 size=700x401
2026-12-03 14:37:00 UTC  READINGS  places=13 letters=24 seen_sha256=da8e07f3a6dbdbf7858595bd7c7f4234ee654a4b95466eb3ac94dbb18a65d468
2026-12-03 14:41:37 UTC  APPLY  places=13 changed=11 page_sha256=86d83af724f24ac9b643a8ff5b9096a5de50b8a62124ff21f90d76c7b18803c9 answers_sha256=003cc6a078047d568bdb1f937b058b65c798da912beb6079c4d51745c3ca09cb unknown_commands=0
2026-12-03 14:41:37 UTC  DONE  all conditions hold
```
