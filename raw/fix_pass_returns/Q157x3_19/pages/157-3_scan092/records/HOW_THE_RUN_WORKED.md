# How the run worked: Q157x3_19_157-3_092

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_19_157-3_092

Page: cote 157-3, scan 92. Written by tools/done.py from out/progress.log, 2026-12-03 15:52:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:46:50 UTC  PLACES  places=9 pictures=6 his=0 placed_by_map=23
2026-12-03 15:48:13 UTC  CROP  P05 P05_c01.jpg scan_box=883,391,1203,479 size=700x192
2026-12-03 15:48:14 UTC  CROP  P08 P08_c01.jpg scan_box=1102,567,1248,623 size=700x268
2026-12-03 15:48:14 UTC  CROP  P09 P09_c01.jpg scan_box=1312,602,1463,689 size=700x403
2026-12-03 15:48:14 UTC  CROP  P13 P13_c01.jpg scan_box=826,882,1010,945 size=700x240
2026-12-03 15:48:14 UTC  CROP  P15 P15_c01.jpg scan_box=239,983,718,1286 size=700x443
2026-12-03 15:48:15 UTC  CROP  P16 P16_c01.jpg scan_box=1160,913,1376,996 size=700x269 on=G03
2026-12-03 15:48:15 UTC  CROP  P17 P17_c01.jpg scan_box=375,1404,621,1569 size=700x470
2026-12-03 15:48:15 UTC  CROP  P17 P17_c02.jpg scan_box=729,1404,1123,1528 size=700x220
2026-12-03 15:48:15 UTC  CROP  P24 P24_c01.jpg scan_box=34,99,262,473 size=427x700
2026-12-03 15:48:16 UTC  CROP  P25 P25_c01.jpg scan_box=15,475,272,789 size=573x700
2026-12-03 15:48:16 UTC  CROP  P25 P25_c02.jpg scan_box=18,817,276,1115 size=606x700
2026-12-03 15:48:16 UTC  CROP  X01 X01_c01.jpg scan_box=563,901,792,973 size=700x220 on=G02
2026-12-03 15:50:17 UTC  READINGS  places=9 letters=9 seen_sha256=ae3a1a74e0d7b93012360d743dc251df1a47b03e8c5b57279e5be45b88204f77
2026-12-03 15:52:34 UTC  APPLY  places=9 changed=10 page_sha256=cc4d56a499b478817837406b1da205144302f52cb56140f677399490a50bf440 answers_sha256=139d8ae4d9422297113aa83a0998e495cb2faaee551ede66fd484a9e2c646e8d unknown_commands=0
2026-12-03 15:52:34 UTC  DONE  all conditions hold
```
