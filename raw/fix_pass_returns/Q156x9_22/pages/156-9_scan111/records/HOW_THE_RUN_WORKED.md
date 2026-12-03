# How the run worked: Q156x9_22_156-9_111

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_22_156-9_111

Page: cote 156-9, scan 111. Written by tools/done.py from out/progress.log, 2026-12-03 15:12:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 10 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 4 |
| SKELETON | 2 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 12 |
| medium | 3 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:55:24 UTC  PLACES  places=15 pictures=6 his=0 placed_by_map=16
2026-12-03 14:56:14 UTC  CROP  P01 P01_c01.jpg scan_box=197,103,486,197 size=700x228
2026-12-03 14:56:14 UTC  CROP  P02 P02_c01.jpg scan_box=472,22,946,126 size=700x154
2026-12-03 14:56:14 UTC  CROP  P02 P02_c02.jpg scan_box=883,0,1393,123 size=700x169
2026-12-03 14:56:15 UTC  CROP  P03 P03_c01.jpg scan_box=1352,120,1661,224 size=700x236
2026-12-03 14:56:15 UTC  CROP  P05 P05_c01.jpg scan_box=653,517,832,609 size=700x360
2026-12-03 14:56:15 UTC  CROP  P06 P06_c01.jpg scan_box=277,1016,599,1113 size=700x211
2026-12-03 14:56:15 UTC  CROP  P07 P07_c01.jpg scan_box=1089,1007,1196,1090 size=700x543
2026-12-03 14:56:16 UTC  CROP  P08 P08_c01.jpg scan_box=276,1232,423,1327 size=700x452
2026-12-03 14:56:16 UTC  CROP  P10 P10_c01.jpg scan_box=466,1701,618,1822 size=700x557
2026-12-03 14:56:16 UTC  CROP  P11 P11_c01.jpg scan_box=777,1735,875,1818 size=700x593
2026-12-03 14:56:16 UTC  CROP  P12 P12_c01.jpg scan_box=1228,1714,1428,1816 size=700x357
2026-12-03 14:56:16 UTC  CROP  P13 P13_c01.jpg scan_box=1378,1821,1471,1887 size=700x497
2026-12-03 14:56:17 UTC  CROP  P14 P14_c01.jpg scan_box=315,1922,741,2019 size=700x159
2026-12-03 14:56:17 UTC  CROP  P15 P15_c01.jpg scan_box=725,2215,873,2321 size=700x501
2026-12-03 14:56:17 UTC  CROP  P16 P16_c01.jpg scan_box=910,2218,993,2291 size=700x616
2026-12-03 14:56:17 UTC  CROP  P17 P17_c01.jpg scan_box=29,1313,278,1565 size=692x700
2026-12-03 14:57:32 UTC  CROP  P15 P15_c02.jpg scan_box=1014,2223,1162,2314 size=700x430
2026-12-03 14:57:32 UTC  CROP  P13 P13_c02.jpg scan_box=685,1421,789,1508 size=700x586 on=G03
2026-12-03 14:58:03 UTC  READINGS  places=15 letters=28 seen_sha256=f1579b233525be8547597b736f9d3fbd22817854ea78ecf6155a19f1294b0a89
2026-12-03 15:01:25 UTC  APPLY  places=15 changed=12 page_sha256=eeef3fe420da8db47e5fad3d7adf34b2ac853510814dfc2be2a6674674322948 answers_sha256=04f757a4be646ee0d965bc0ad58fc606c863665c91689d4f72249ce0db077ed8 unknown_commands=0
2026-12-03 15:01:25 UTC  DONE  all conditions hold
2026-12-03 15:12:49 UTC  DONE  all conditions hold
```
