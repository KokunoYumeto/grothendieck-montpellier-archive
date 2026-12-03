# How the run worked: Q157x4_13_157-4_064

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_13_157-4_064

Page: cote 157-4, scan 64. Written by tools/done.py from out/progress.log, 2026-12-03 15:49:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 1 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 2 |
| low | 2 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:40:20 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=22
2026-12-03 15:41:49 UTC  CROP  P08 P08_c01.jpg scan_box=206,691,408,779 size=700x305
2026-12-03 15:41:49 UTC  CROP  P09 P09_c01.jpg scan_box=407,841,723,946 size=700x233
2026-12-03 15:41:49 UTC  CROP  P09 P09_c02.jpg scan_box=922,794,1606,919 size=700x128
2026-12-03 15:41:50 UTC  CROP  P10 P10_c01.jpg scan_box=664,969,917,1095 size=700x349
2026-12-03 15:41:50 UTC  CROP  P10 P10_c02.jpg scan_box=964,968,1391,1069 size=700x166
2026-12-03 15:41:50 UTC  CROP  P11 P11_c01.jpg scan_box=227,1217,441,1314 size=700x317
2026-12-03 15:41:50 UTC  CROP  P12 P12_c01.jpg scan_box=944,1138,1136,1260 size=700x445
2026-12-03 15:41:51 UTC  CROP  P14 P14_c01.jpg scan_box=233,1403,611,1534 size=700x243
2026-12-03 15:41:51 UTC  CROP  P16 P16_c01.jpg scan_box=1359,1396,1659,1525 size=700x301
2026-12-03 15:41:51 UTC  CROP  P17 P17_c01.jpg scan_box=769,1608,938,1705 size=700x402
2026-12-03 15:41:52 UTC  CROP  P18 P18_c01.jpg scan_box=1251,1542,1563,1642 size=700x224
2026-12-03 15:41:52 UTC  CROP  P20 P20_c01.jpg scan_box=752,1880,1029,1993 size=700x286
2026-12-03 15:41:52 UTC  CROP  P20 P20_c02.jpg scan_box=1034,1857,1426,1966 size=700x195
2026-12-03 15:41:52 UTC  CROP  P22 P22_c01.jpg scan_box=864,2208,1016,2291 size=700x382
2026-12-03 15:44:06 UTC  CROP  P09 P09_c03.jpg scan_box=1389,793,1616,881 size=700x271
2026-12-03 15:44:37 UTC  READINGS  places=11 letters=11 seen_sha256=aca30683608a3e37b2d036ee879c5a89e4b087443f942afc83da4afa2493cc6a
2026-12-03 15:47:23 UTC  CROP-REFUSED  P22 used=15 cap=15
2026-12-03 15:49:44 UTC  APPLY  places=11 changed=9 page_sha256=25289b778304b27c55abd762070e6703089a86ffbcd394e15e61b98e425a8279 answers_sha256=ff100659a190f85681ddad578faaa5d9d748586bb5519ca26cf87d62990436c5 unknown_commands=0
2026-12-03 15:49:44 UTC  DONE  all conditions hold
```
