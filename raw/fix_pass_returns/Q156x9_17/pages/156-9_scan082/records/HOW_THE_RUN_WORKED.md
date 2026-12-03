# How the run worked: Q156x9_17_156-9_082

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_17_156-9_082

Page: cote 156-9, scan 82. Written by tools/done.py from out/progress.log, 2026-12-03 14:18:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 9 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 12 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 2 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:09:58 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=22
2026-12-03 14:11:19 UTC  CROP  P01 P01_c01.jpg scan_box=907,124,998,235 size=574x700
2026-12-03 14:11:20 UTC  CROP  P02 P02_c01.jpg scan_box=482,239,1009,336 size=700x129
2026-12-03 14:11:20 UTC  CROP  P02 P02_c02.jpg scan_box=1029,239,1415,387 size=700x268
2026-12-03 14:11:20 UTC  CROP  P04 P04_c01.jpg scan_box=1271,354,1631,458 size=700x202
2026-12-03 14:11:20 UTC  CROP  P05 P05_c01.jpg scan_box=1411,423,1659,528 size=700x296
2026-12-03 14:11:20 UTC  CROP  P06 P06_c01.jpg scan_box=283,540,489,631 size=700x309
2026-12-03 14:11:20 UTC  CROP  P07 P07_c01.jpg scan_box=511,531,597,668 size=439x700
2026-12-03 14:11:20 UTC  CROP  P08 P08_c01.jpg scan_box=541,696,817,806 size=700x279
2026-12-03 14:11:21 UTC  CROP  P09 P09_c01.jpg scan_box=1054,696,1335,803 size=700x267
2026-12-03 14:11:21 UTC  CROP  P11 P11_c01.jpg scan_box=827,1090,1197,1186 size=700x182
2026-12-03 14:11:21 UTC  CROP  P13 P13_c01.jpg scan_box=1169,1419,1300,1484 size=700x347
2026-12-03 14:11:21 UTC  CROP  P15 P15_c01.jpg scan_box=476,1608,707,1708 size=700x303
2026-12-03 14:11:21 UTC  CROP  P17 P17_c01.jpg scan_box=766,1771,1159,1864 size=700x166
2026-12-03 14:11:22 UTC  CROP  P18 P18_c01.jpg scan_box=1202,1908,1580,2075 size=700x309
2026-12-03 14:11:22 UTC  CROP  P18 P18_c02.jpg scan_box=823,1928,1173,2064 size=700x272
2026-12-03 14:11:22 UTC  CROP  P22 P22_c01.jpg scan_box=297,2282,391,2334 size=700x387
2026-12-03 14:11:22 UTC  CROP  P23 P23_c01.jpg scan_box=1,37,369,447 size=628x700 on=G01
2026-12-03 14:11:22 UTC  CROP  P23 P23_c02.jpg scan_box=2,374,278,786 size=469x700 on=G01
2026-12-03 14:12:47 UTC  READINGS  places=16 letters=27 seen_sha256=fabf1e24c9b78f94422861ec1208020b7d15ef83239504593abedc585ff6bc19
2026-12-03 14:15:02 UTC  CROP  X01 X01_c01.jpg scan_box=551,1009,637,1113 size=579x700 on=G02
2026-12-03 14:15:02 UTC  CROP  X02 X02_c01.jpg scan_box=494,1225,587,1353 size=509x700 on=G02
2026-12-03 14:18:12 UTC  APPLY  places=16 changed=15 page_sha256=e0e3186d1355ee86d4cdefa4a10352d7d75f2249fad099132c2959a90f39cf04 answers_sha256=72787b09feb146d7ce00bd8540637dae7645cafd02ab06645ab0dfc2a6c05d2f unknown_commands=0
2026-12-03 14:18:12 UTC  DONE  all conditions hold
```
