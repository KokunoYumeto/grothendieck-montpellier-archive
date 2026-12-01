# How the run worked: R79_08_79_101

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run R79_08_79_101

Page: cote 79, scan 101. Written by tools/done.py from out/progress.log, 2026-12-01 18:07:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 7 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 18:02:01 UTC  PLACES  places=9 pictures=5 his=0 placed_by_map=9
2026-12-01 18:02:43 UTC  CROP  P01 P01_c01.jpg scan_box=311,30,703,143 size=700x202
2026-12-01 18:02:44 UTC  CROP  P02 P02_c01.jpg scan_box=654,410,847,583 size=700x627
2026-12-01 18:02:44 UTC  CROP  P02 P02_c02.jpg scan_box=689,267,1055,402 size=700x258
2026-12-01 18:02:44 UTC  CROP  P03 P03_c01.jpg scan_box=590,564,884,706 size=700x338
2026-12-01 18:02:44 UTC  CROP  P03 P03_c02.jpg scan_box=801,547,1272,676 size=700x192
2026-12-01 18:02:45 UTC  CROP  P06 P06_c01.jpg scan_box=267,965,396,1055 size=700x488
2026-12-01 18:02:45 UTC  CROP  P07 P07_c01.jpg scan_box=857,1031,1127,1171 size=700x363
2026-12-01 18:02:45 UTC  CROP  P12 P12_c01.jpg scan_box=790,1234,1092,1371 size=700x318
2026-12-01 18:02:45 UTC  CROP  P12 P12_c02.jpg scan_box=1361,1222,1657,1334 size=700x265
2026-12-01 18:02:46 UTC  CROP  P13 P13_c01.jpg scan_box=270,1516,922,1628 size=700x120
2026-12-01 18:02:46 UTC  CROP  P14 P14_c01.jpg scan_box=535,1893,1302,2084 size=700x174
2026-12-01 18:02:46 UTC  CROP  P15 P15_c01.jpg scan_box=283,1824,734,2002 size=700x276
2026-12-01 18:02:46 UTC  CROP  P15 P15_c02.jpg scan_box=1196,1770,1655,1974 size=700x311
2026-12-01 18:03:35 UTC  READINGS  places=9 letters=18 seen_sha256=e12772c1381f18c21877b79c38741a5bf880728cad542a6105f9fbff2db897cd
2026-12-01 18:05:58 UTC  APPLY  places=9 changed=1 page_sha256=8b8498caf4e5bc52ae2d9c396ee3b1fd51a15eeda77ebc642c937fb4cc372460 answers_sha256=3a9dbdd53520791c7d1eb87f3fa2fff0d9371c894e176383f40988370d609c97 unknown_commands=0
2026-12-01 18:05:58 UTC  DONE  all conditions hold
2026-12-01 18:07:33 UTC  DONE  all conditions hold
```
