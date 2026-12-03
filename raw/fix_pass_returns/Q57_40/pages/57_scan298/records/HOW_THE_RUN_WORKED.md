# How the run worked: Q57_40_57_298

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_40_57_298

Page: cote 57, scan 298. Written by tools/done.py from out/progress.log, 2026-12-03 15:51:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 5 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SENSE | 4 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 10 |
| low | 3 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:28:49 UTC  PLACES  places=20 pictures=3 his=0 placed_by_map=25
2026-12-03 15:30:14 UTC  CROP  P01 P01_c01.jpg scan_box=399,82,648,201 size=700x335
2026-12-03 15:30:14 UTC  CROP  P02 P02_c01.jpg scan_box=865,286,1198,453 size=700x351
2026-12-03 15:30:14 UTC  CROP  P03 P03_c01.jpg scan_box=386,493,774,596 size=700x186
2026-12-03 15:30:14 UTC  CROP  P04 P04_c01.jpg scan_box=742,533,1056,712 size=700x399
2026-12-03 15:30:15 UTC  CROP  P05 P05_c01.jpg scan_box=510,757,1218,895 size=700x136
2026-12-03 15:30:15 UTC  CROP  P05 P05_c02.jpg scan_box=1329,754,1647,855 size=700x222
2026-12-03 15:30:15 UTC  CROP  P07 P07_c01.jpg scan_box=502,886,725,973 size=700x273
2026-12-03 15:30:16 UTC  CROP  P08 P08_c01.jpg scan_box=891,877,1065,967 size=700x362
2026-12-03 15:30:16 UTC  CROP  P09 P09_c01.jpg scan_box=1050,886,1147,997 size=612x700
2026-12-03 15:30:16 UTC  CROP  P10 P10_c01.jpg scan_box=652,1000,893,1076 size=700x221
2026-12-03 15:30:16 UTC  CROP  P11 P11_c01.jpg scan_box=1105,995,1334,1081 size=700x263
2026-12-03 15:30:17 UTC  CROP  P12 P12_c01.jpg scan_box=1105,1081,1319,1166 size=700x278
2026-12-03 15:30:17 UTC  CROP  P12 P12_c02.jpg scan_box=1096,1192,1317,1264 size=700x228
2026-12-03 15:30:17 UTC  CROP  P13 P13_c01.jpg scan_box=510,1219,1303,1338 size=700x105
2026-12-03 15:30:18 UTC  CROP  P14 P14_c01.jpg scan_box=349,1478,699,1578 size=700x200
2026-12-03 15:30:18 UTC  CROP  P15 P15_c01.jpg scan_box=874,1477,1249,1618 size=700x263
2026-12-03 15:30:18 UTC  CROP  P16 P16_c01.jpg scan_box=336,1590,702,1694 size=700x199
2026-12-03 15:30:19 UTC  CROP  P17 P17_c01.jpg scan_box=701,1594,1218,1692 size=700x133
2026-12-03 15:30:19 UTC  CROP  P19 P19_c01.jpg scan_box=687,1721,924,1799 size=700x230
2026-12-03 15:30:19 UTC  CROP  P22 P22_c01.jpg scan_box=484,1947,621,2033 size=700x439
2026-12-03 15:30:19 UTC  CROP  P24 P24_c01.jpg scan_box=865,2064,1024,2135 size=700x313
2026-12-03 15:30:20 UTC  CROP  P26 P26_c01.jpg scan_box=1220,126,1682,305 size=700x271 on=G01
2026-12-03 15:31:57 UTC  READINGS  places=20 letters=39 seen_sha256=11c0206d084413dde0afce366d89d58e53ed37231389741188f7c1c2485210bc
2026-12-03 15:34:53 UTC  CROP  P14 P14_c02.jpg scan_box=682,1504,797,1587 size=700x505
2026-12-03 15:34:53 UTC  CROP  X01 X01_c01.jpg scan_box=450,1717,582,1807 size=700x477 on=G03
2026-12-03 15:34:54 UTC  CROP  X02 X02_c01.jpg scan_box=1381,1941,1551,2037 size=700x395 on=G03
2026-12-03 15:34:54 UTC  CROP  X03 X03_c01.jpg scan_box=1317,2044,1540,2144 size=700x314 on=G03
2026-12-03 15:37:37 UTC  APPLY  places=20 changed=13 page_sha256=a3b7890d2139dff3ec5d897c03b1ac722c3606fa06d1e96bf6b7e1d3aafb569d answers_sha256=4664b62b421ce2b7d6b48cfc1ee9426aedf49116c4637fd0fc18ecdc8fc091a2 unknown_commands=0
2026-12-03 15:37:37 UTC  DONE  all conditions hold
2026-12-03 15:51:13 UTC  DONE  all conditions hold
```
