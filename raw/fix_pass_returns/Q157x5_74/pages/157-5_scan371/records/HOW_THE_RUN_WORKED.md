# How the run worked: Q157x5_74_157-5_371

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_74_157-5_371

Page: cote 157-5, scan 371. Written by tools/done.py from out/progress.log, 2026-12-03 20:18:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| changed, without a close-up | 1 |
| kept, on a close-up | 3 |

Changed without a close-up: P13 (none (G03 x0.64)).

## The log

```
2026-12-03 20:13:37 UTC  PLACES  places=8 pictures=3 his=0 placed_by_map=17
2026-12-03 20:13:46 UTC  CROP  P02 P02_c01.jpg scan_box=739,17,1255,193 size=700x239
2026-12-03 20:13:46 UTC  CROP  P02 P02_c02.jpg scan_box=1139,17,1664,200 size=700x244
2026-12-03 20:13:46 UTC  CROP  P03 P03_c01.jpg scan_box=228,189,658,343 size=700x251
2026-12-03 20:13:46 UTC  CROP  P03 P03_c02.jpg scan_box=586,188,1001,340 size=700x256
2026-12-03 20:13:46 UTC  CROP  P05 P05_c01.jpg scan_box=213,489,411,624 size=700x477
2026-12-03 20:13:46 UTC  CROP  P07 P07_c01.jpg scan_box=173,885,467,1037 size=700x362
2026-12-03 20:13:46 UTC  CROP  P07 P07_c02.jpg scan_box=559,820,1020,997 size=700x269
2026-12-03 20:13:47 UTC  CROP  P07 P07_c03.jpg scan_box=1063,702,1653,994 size=700x346
2026-12-03 20:13:47 UTC  CROP  P11 P11_c01.jpg scan_box=850,1629,1171,1779 size=700x327
2026-12-03 20:13:47 UTC  CROP  P12 P12_c01.jpg scan_box=1406,1584,1623,1715 size=700x423
2026-12-03 20:13:47 UTC  CROP  P14 P14_c01.jpg scan_box=929,1877,1127,2000 size=700x435
2026-12-03 20:14:01 UTC  READINGS  places=8 letters=8 seen_sha256=6420558e8f920bf4e31e2d280fdd25bbd30b474ea78b56eeac0f492147b3d9ae
2026-12-03 20:14:07 UTC  CROP  X01 X01_c01.jpg scan_box=178,1161,432,1323 size=700x446 on=G02
2026-12-03 20:14:07 UTC  CROP  X02 X02_c01.jpg scan_box=648,700,1074,870 size=700x279 on=G02
2026-12-03 20:14:07 UTC  CROP  X03 X03_c01.jpg scan_box=1147,1467,1344,1600 size=700x473 on=G03
2026-12-03 20:14:33 UTC  APPLY  places=8 changed=5 page_sha256=d4a42c013c740dec518635fc457675a18adb392726d5d84a4af225916f5594a9 answers_sha256=7b73c195572de8cbbb4858ddc2f539f289295d4049896dbd8899d1f222b30eee unknown_commands=0
2026-12-03 20:14:33 UTC  DONE  all conditions hold
2026-12-03 20:18:41 UTC  DONE  all conditions hold
```
