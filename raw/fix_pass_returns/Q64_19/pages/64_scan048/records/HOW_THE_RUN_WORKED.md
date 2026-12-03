# How the run worked: Q64_19_64_048

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_19_64_048

Page: cote 64, scan 48. Written by tools/done.py from out/progress.log, 2026-12-03 15:26:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 11 |
| low | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:21:33 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=21
2026-12-03 15:22:51 UTC  CROP  P01 P01_c01.jpg scan_box=1245,43,1352,119 size=700x497
2026-12-03 15:22:51 UTC  CROP  P03 P03_c01.jpg scan_box=807,148,896,200 size=700x409
2026-12-03 15:22:52 UTC  CROP  P06 P06_c01.jpg scan_box=1498,599,1594,661 size=700x452
2026-12-03 15:22:53 UTC  CROP  P08 P08_c01.jpg scan_box=463,1115,777,1218 size=700x230
2026-12-03 15:22:53 UTC  CROP  P09 P09_c01.jpg scan_box=1080,1027,1645,1113 size=700x107
2026-12-03 15:22:54 UTC  CROP  P10 P10_c01.jpg scan_box=828,1098,1148,1201 size=700x225
2026-12-03 15:22:54 UTC  CROP  P11 P11_c01.jpg scan_box=1392,1046,1643,1192 size=700x407
2026-12-03 15:22:55 UTC  CROP  P13 P13_c01.jpg scan_box=937,1378,1566,1486 size=700x120
2026-12-03 15:22:55 UTC  CROP  P14 P14_c01.jpg scan_box=1366,1429,1526,1496 size=700x293
2026-12-03 15:22:55 UTC  CROP  P15 P15_c01.jpg scan_box=471,1669,793,1775 size=700x230
2026-12-03 15:22:56 UTC  CROP  P16 P16_c01.jpg scan_box=620,1747,1091,1861 size=700x169
2026-12-03 15:22:57 UTC  CROP  P16 P16_c02.jpg scan_box=1351,1833,1587,1925 size=700x273
2026-12-03 15:22:57 UTC  CROP  P17 P17_c01.jpg scan_box=691,1909,1183,1994 size=700x121
2026-12-03 15:22:57 UTC  CROP  P18 P18_c01.jpg scan_box=827,2020,909,2077 size=700x487
2026-12-03 15:22:57 UTC  CROP  P19 P19_c01.jpg scan_box=1132,1970,1263,2057 size=700x465
2026-12-03 15:23:50 UTC  CROP  X01 X01_c01.jpg scan_box=623,912,748,1005 size=700x521 on=G02
2026-12-03 15:23:51 UTC  READINGS  places=14 letters=27 seen_sha256=9170a2b24bcf5b8a7d20855781794d9313173c384face52388091baea8202525
2026-12-03 15:25:25 UTC  CROP  P16 P16_c03.jpg scan_box=1229,1789,1641,1867 size=700x133
2026-12-03 15:25:25 UTC  CROP  X02 X02_c01.jpg scan_box=1081,1027,1642,1183 size=700x195 on=G02
2026-12-03 15:26:46 UTC  APPLY-STOPPED  out/extra.tsv, row 2: that stretch lies inside a place of out/places.tsv; decide it in its row there.
2026-12-03 15:26:57 UTC  APPLY  places=14 changed=10 page_sha256=3638d586050564e51da5af22232bc721646340a5df61ceaacf0ab4fa6e24ee04 answers_sha256=99b7b4b0bc67f9e688223c8393e937dec485cdc0c0fee3efec27252fe8f216b9 unknown_commands=0
2026-12-03 15:26:57 UTC  DONE  all conditions hold
```
