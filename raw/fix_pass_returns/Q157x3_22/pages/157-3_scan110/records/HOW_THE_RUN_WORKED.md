# How the run worked: Q157x3_22_157-3_110

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_22_157-3_110

Page: cote 157-3, scan 110. Written by tools/done.py from out/progress.log, 2026-12-03 17:35:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 3 |
| low | 4 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:19:58 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=21
2026-12-03 17:21:33 UTC  CROP  P02 P02_c01.jpg scan_box=1502,190,1665,287 size=700x417
2026-12-03 17:21:33 UTC  CROP  P04 P04_c01.jpg scan_box=1098,459,1287,533 size=700x274
2026-12-03 17:21:34 UTC  CROP  P05 P05_c01.jpg scan_box=1498,423,1665,513 size=700x377
2026-12-03 17:21:34 UTC  CROP  P11 P11_c01.jpg scan_box=759,1629,944,1699 size=700x265
2026-12-03 17:21:34 UTC  CROP  P13 P13_c01.jpg scan_box=1328,1666,1424,1755 size=700x649
2026-12-03 17:21:34 UTC  CROP  P14 P14_c01.jpg scan_box=1548,1648,1660,1768 size=653x700
2026-12-03 17:21:34 UTC  CROP  P15 P15_c01.jpg scan_box=620,1905,702,1992 size=660x700
2026-12-03 17:21:34 UTC  CROP  P17 P17_c01.jpg scan_box=248,2066,384,2155 size=700x458
2026-12-03 17:21:35 UTC  CROP  P18 P18_c01.jpg scan_box=704,2107,907,2211 size=700x359
2026-12-03 17:21:35 UTC  CROP  P19 P19_c01.jpg scan_box=1415,2024,1590,2200 size=696x700
2026-12-03 17:22:59 UTC  READINGS  places=10 letters=10 seen_sha256=1178e6659103a7b4bad79027c2133c0a6b4754b4270aa7b1538f10da70c23b92
2026-12-03 17:24:34 UTC  CROP  X01 X01_c01.jpg scan_box=1392,522,1489,578 size=700x404 on=G02
2026-12-03 17:24:34 UTC  CROP  X02 X02_c01.jpg scan_box=402,1972,923,2085 size=700x152 on=G04
2026-12-03 17:26:41 UTC  APPLY  places=10 changed=7 page_sha256=a410adda945cf23f56899c34792b8688c35f4e8bfe99e1f6d4e94e1233c4132b answers_sha256=1ef23f7fff2e1ee1b5d04fe2f9c1c29983abfb733703ece18fe0deab7e3f3fbd unknown_commands=0
2026-12-03 17:26:41 UTC  DONE  all conditions hold
2026-12-03 17:35:08 UTC  DONE  all conditions hold
```
