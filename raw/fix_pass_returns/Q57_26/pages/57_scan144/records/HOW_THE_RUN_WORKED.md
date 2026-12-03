# How the run worked: Q57_26_57_144

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_26_57_144

Page: cote 57, scan 144. Written by tools/done.py from out/progress.log, 2026-12-03 15:35:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 2 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:32:48 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=13
2026-12-03 15:33:32 UTC  CROP  P01 P01_c01.jpg scan_box=852,54,1183,138 size=700x178
2026-12-03 15:33:32 UTC  CROP  P02 P02_c01.jpg scan_box=882,241,1044,298 size=700x246
2026-12-03 15:33:33 UTC  CROP  P02 P02_c02.jpg scan_box=881,360,1086,436 size=700x260
2026-12-03 15:33:33 UTC  CROP  P02 P02_c03.jpg scan_box=694,291,884,391 size=700x368
2026-12-03 15:33:33 UTC  CROP  P04 P04_c01.jpg scan_box=332,673,596,764 size=700x241
2026-12-03 15:33:33 UTC  CROP  P05 P05_c01.jpg scan_box=1057,626,1287,713 size=700x265
2026-12-03 15:33:33 UTC  CROP  P10 P10_c01.jpg scan_box=706,1532,987,1640 size=700x269
2026-12-03 15:33:34 UTC  CROP  P11 P11_c01.jpg scan_box=450,1667,526,1738 size=700x654
2026-12-03 15:33:34 UTC  CROP  P12 P12_c01.jpg scan_box=751,1734,946,1815 size=700x291
2026-12-03 15:33:34 UTC  CROP  P12 P12_c02.jpg scan_box=971,1723,1252,1806 size=700x207
2026-12-03 15:33:34 UTC  CROP  P13 P13_c01.jpg scan_box=920,1871,1021,1946 size=700x520
2026-12-03 15:33:35 UTC  CROP  P13 P13_c02.jpg scan_box=655,1917,813,1987 size=700x310
2026-12-03 15:34:08 UTC  READINGS  places=8 letters=16 seen_sha256=0c55f6136b2b4edc10ecfe021f8b74306705e12f742307b0e94bb9b418653604
2026-12-03 15:34:42 UTC  CROP  X01 X01_c01.jpg scan_box=1173,701,1362,799 size=700x363 on=G03
2026-12-03 15:35:13 UTC  APPLY  places=8 changed=6 page_sha256=ed877fb65605dfb19dc809d713657087bd556f3c3a477da5828665c05f8c5f63 answers_sha256=52e2779623a61b4b947a931da9c4b1d1b71bc815a19bc55c4211f6bbab00fdc0 unknown_commands=0
2026-12-03 15:35:13 UTC  DONE  all conditions hold
```
