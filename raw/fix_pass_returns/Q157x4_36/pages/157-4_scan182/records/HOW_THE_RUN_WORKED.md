# How the run worked: Q157x4_36_157-4_182

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_36_157-4_182

Page: cote 157-4, scan 182. Written by tools/done.py from out/progress.log, 2026-12-03 15:57:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:38:27 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=24
2026-12-03 15:39:56 UTC  CROP  P01 P01_c01.jpg scan_box=1282,43,1402,143 size=700x583
2026-12-03 15:39:56 UTC  CROP  P08 P08_c01.jpg scan_box=553,434,855,633 size=700x461
2026-12-03 15:39:57 UTC  CROP  P08 P08_c02.jpg scan_box=1011,399,1265,518 size=700x328
2026-12-03 15:39:57 UTC  CROP  P10 P10_c01.jpg scan_box=977,586,1091,691 size=700x645
2026-12-03 15:39:57 UTC  CROP  P12 P12_c01.jpg scan_box=1258,678,1518,767 size=700x240
2026-12-03 15:39:58 UTC  CROP  P14 P14_c01.jpg scan_box=810,974,1095,1068 size=700x231
2026-12-03 15:39:58 UTC  CROP  P17 P17_c01.jpg scan_box=505,1172,884,1376 size=700x377
2026-12-03 15:39:58 UTC  CROP  P17 P17_c02.jpg scan_box=947,1150,1390,1348 size=700x313
2026-12-03 15:39:59 UTC  CROP  P18 P18_c01.jpg scan_box=1075,1433,1182,1506 size=700x478
2026-12-03 15:39:59 UTC  CROP  P19 P19_c01.jpg scan_box=668,1639,1101,1762 size=700x199 on=G04
2026-12-03 15:39:59 UTC  CROP  P19 P19_c02.jpg scan_box=1294,1576,1621,1673 size=700x208 on=G04
2026-12-03 15:40:00 UTC  CROP  P20 P20_c01.jpg scan_box=666,1853,1169,1968 size=700x160
2026-12-03 15:40:00 UTC  CROP  P20 P20_c02.jpg scan_box=1268,1807,1575,1918 size=700x253
2026-12-03 15:40:00 UTC  CROP  P21 P21_c01.jpg scan_box=453,1976,927,2091 size=700x170
2026-12-03 15:40:01 UTC  CROP  P22 P22_c01.jpg scan_box=1309,1942,1454,2016 size=700x357
2026-12-03 15:40:01 UTC  CROP  P23 P23_c01.jpg scan_box=819,2059,1123,2223 size=700x378
2026-12-03 15:40:01 UTC  CROP  P23 P23_c02.jpg scan_box=1200,2041,1620,2179 size=700x230
2026-12-03 15:40:01 UTC  CROP  X01 X01_c01.jpg scan_box=686,1011,787,1073 size=700x430 on=G02
2026-12-03 15:41:53 UTC  READINGS  places=12 letters=12 seen_sha256=f491c258f2f1e1ca8589b8e38fa729d0de5d1ed911b2bbe313fa0cc5ba3680a8
2026-12-03 15:43:56 UTC  APPLY  places=12 changed=10 page_sha256=0b884fdc07a0ae492d50da4e28c6f83074101b4f878d3f1207cc419978054e6b answers_sha256=8c832c10caa8bd29928bf28491f62678d880f1bce3a75a87b7ba331a8d1f38ec unknown_commands=0
2026-12-03 15:43:57 UTC  DONE  all conditions hold
2026-12-03 15:57:24 UTC  DONE  all conditions hold
```
