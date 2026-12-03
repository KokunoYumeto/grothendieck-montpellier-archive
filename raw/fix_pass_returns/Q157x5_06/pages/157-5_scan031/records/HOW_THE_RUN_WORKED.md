# How the run worked: Q157x5_06_157-5_031

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_06_157-5_031

Page: cote 157-5, scan 31. Written by tools/done.py from out/progress.log, 2026-12-03 17:14:06 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 9 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:07:05 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=24
2026-12-03 17:08:06 UTC  CROP  P02 P02_c01.jpg scan_box=239,259,671,366 size=700x173
2026-12-03 17:08:06 UTC  CROP  P05 P05_c01.jpg scan_box=1516,456,1616,528 size=700x504 on=G01
2026-12-03 17:08:06 UTC  CROP  P05 P05_c02.jpg scan_box=287,628,832,715 size=700x112
2026-12-03 17:08:07 UTC  CROP  P06 P06_c01.jpg scan_box=904,560,1235,659 size=700x209
2026-12-03 17:08:07 UTC  CROP  P07 P07_c01.jpg scan_box=450,724,667,804 size=700x258
2026-12-03 17:08:07 UTC  CROP  P08 P08_c01.jpg scan_box=344,1007,471,1148 size=630x700
2026-12-03 17:08:07 UTC  CROP  P13 P13_c01.jpg scan_box=1288,1305,1458,1450 size=700x597
2026-12-03 17:08:07 UTC  CROP  P15 P15_c01.jpg scan_box=1329,1418,1649,1561 size=700x313
2026-12-03 17:08:08 UTC  CROP  P16 P16_c01.jpg scan_box=650,1647,814,1739 size=700x393
2026-12-03 17:08:08 UTC  CROP  P17 P17_c01.jpg scan_box=728,1697,1130,1824 size=700x221
2026-12-03 17:08:08 UTC  CROP  P21 P21_c01.jpg scan_box=513,2230,787,2342 size=700x286
2026-12-03 17:08:08 UTC  CROP  P22 P22_c01.jpg scan_box=966,2245,1069,2326 size=700x550
2026-12-03 17:08:09 UTC  CROP  P24 P24_c01.jpg scan_box=1489,2254,1705,2355 size=700x327
2026-12-03 17:08:09 UTC  CROP  P25 P25_c01.jpg scan_box=0,1495,367,1948 size=567x700 on=page.jpg
2026-12-03 17:08:09 UTC  CROP  P25 P25_c02.jpg scan_box=20,1116,455,1633 size=589x700 on=page.jpg
2026-12-03 17:11:55 UTC  READINGS  places=13 letters=13 seen_sha256=95048f17b54cec0a03b35eb1a737225173d5b37640966699eb68729cf690611a
2026-12-03 17:14:06 UTC  APPLY  places=13 changed=12 page_sha256=751163b382534ed2442c77f36896e5a562475966960072f903f73a0142201473 answers_sha256=63c515faf2b3244e8b7fcf44dc23cf2fea6452f731f9e9ea2e3519cf37dbb5bd unknown_commands=0
2026-12-03 17:14:06 UTC  DONE  all conditions hold
```
