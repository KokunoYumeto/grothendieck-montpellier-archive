# How the run worked: N34_08_34_092

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_08_34_092

Page: cote 34, scan 92. Written by tools/done.py from out/progress.log, 2026-12-01 18:06:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 4 |
| open | 1 |

| decided by | places |
|---|---|
| PAGE | 4 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## The log

```
2026-12-01 17:49:20 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=13
2026-12-01 17:50:14 UTC  CROP  P02 P02_c01.jpg scan_box=587,181,779,277 size=700x350
2026-12-01 17:50:15 UTC  CROP  P02 P02_c02.jpg scan_box=848,177,1325,293 size=700x170
2026-12-01 17:50:15 UTC  CROP  P02 P02_c03.jpg scan_box=1373,183,1587,291 size=700x353
2026-12-01 17:50:15 UTC  CROP  P04 P04_c01.jpg scan_box=630,344,1069,469 size=700x199
2026-12-01 17:50:15 UTC  CROP  P04 P04_c02.jpg scan_box=1061,341,1396,454 size=700x236
2026-12-01 17:50:16 UTC  CROP  P07 P07_c01.jpg scan_box=654,778,906,870 size=700x256
2026-12-01 17:50:17 UTC  CROP  P07 P07_c02.jpg scan_box=1072,738,1590,832 size=700x127
2026-12-01 17:50:18 UTC  CROP  P17 P17_c01.jpg scan_box=1299,1611,1428,1682 size=700x385
2026-12-01 17:50:18 UTC  CROP  P19 P19_c01.jpg scan_box=1063,1713,1183,1788 size=700x438
2026-12-01 17:50:19 UTC  CROP  P24 P24_c01.jpg scan_box=292,2032,418,2101 size=700x383
2026-12-01 17:50:20 UTC  CROP  P27 P27_c01.jpg scan_box=610,49,785,103 size=700x216 on=G01
2026-12-01 17:50:21 UTC  CROP  P27 P27_c02.jpg scan_box=1062,52,1251,115 size=700x233 on=G01
2026-12-01 17:50:22 UTC  CROP  P28 P28_c01.jpg scan_box=11,1185,301,1361 size=700x425 on=page.jpg
2026-12-01 17:50:22 UTC  CROP  P29 P29_c01.jpg scan_box=19,1338,309,1460 size=700x294 on=page.jpg
2026-12-01 17:50:22 UTC  CROP  P28 P28_c02.jpg scan_box=278,1174,857,1410 size=700x285 on=page.jpg
2026-12-01 17:50:23 UTC  CROP  P29 P29_c02.jpg scan_box=811,1177,1383,1422 size=700x300 on=page.jpg
2026-12-01 17:50:23 UTC  CROP  P29 P29_c03.jpg scan_box=1348,1181,1673,1418 size=700x510 on=page.jpg
2026-12-01 17:51:30 UTC  READINGS  places=12 letters=24 seen_sha256=67dc61ba8bf0e97f1450e16a7e2b2ac4a0db57b99558b9e9b56489bce7048a1a
2026-12-01 17:53:45 UTC  APPLY  places=12 changed=6 page_sha256=9203145e36b185cf03df0d6894ed5ed87a7923f0fc2df105ee64a2a822152dff answers_sha256=bb72483aac72abad00ed99ce76b0308de5ff41f352f855039b01e03b78c2cbac unknown_commands=0
2026-12-01 17:53:46 UTC  DONE  all conditions hold
2026-12-01 18:06:58 UTC  DONE  all conditions hold
```
