# How the run worked: P70_01_70_055

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P70_01_70_055

Page: cote 70, scan 55. Written by tools/done.py from out/progress.log, 2026-12-02 08:31:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 6 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SKELETON | 4 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 10 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 2 |
| kept, without a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 07:56:07 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=19
2026-12-02 07:58:07 UTC  CROP  P01 P01_c01.jpg scan_box=376,43,635,155 size=700x303
2026-12-02 07:58:07 UTC  CROP  P01 P01_c02.jpg scan_box=652,86,953,162 size=700x177
2026-12-02 07:58:08 UTC  CROP  P01 P01_c03.jpg scan_box=989,86,1324,178 size=700x192
2026-12-02 07:58:08 UTC  CROP  P01 P01_c04.jpg scan_box=698,155,943,254 size=700x283
2026-12-02 07:58:08 UTC  CROP  P01 P01_c05.jpg scan_box=1001,177,1340,262 size=700x176
2026-12-02 07:58:08 UTC  CROP  P01 P01_c06.jpg scan_box=377,259,662,337 size=700x192
2026-12-02 07:58:08 UTC  CROP  P01 P01_c07.jpg scan_box=719,268,1017,348 size=700x188
2026-12-02 07:58:08 UTC  CROP  P01 P01_c08.jpg scan_box=1069,261,1357,387 size=700x306
2026-12-02 07:58:08 UTC  CROP  P02 P02_c01.jpg scan_box=733,513,1034,606 size=700x216
2026-12-02 07:58:08 UTC  CROP  P03 P03_c01.jpg scan_box=277,634,491,723 size=700x291
2026-12-02 07:58:09 UTC  CROP  P03 P03_c02.jpg scan_box=545,628,838,715 size=700x208
2026-12-02 07:58:09 UTC  CROP  P03 P03_c03.jpg scan_box=937,630,1128,724 size=700x345
2026-12-02 07:58:09 UTC  CROP  P06 P06_c01.jpg scan_box=1285,1053,1662,1141 size=700x163
2026-12-02 07:58:09 UTC  CROP  P07 P07_c01.jpg scan_box=860,1276,1139,1379 size=700x258
2026-12-02 07:58:09 UTC  CROP  P09 P09_c01.jpg scan_box=589,1538,939,1673 size=700x270
2026-12-02 07:58:09 UTC  CROP  P09 P09_c02.jpg scan_box=968,1535,1171,1640 size=700x362
2026-12-02 07:58:09 UTC  CROP  P12 P12_c01.jpg scan_box=291,1921,560,2019 size=700x255
2026-12-02 07:58:10 UTC  CROP  P16 P16_c01.jpg scan_box=532,2034,661,2113 size=700x429
2026-12-02 07:58:10 UTC  CROP  P19 P19_c01.jpg scan_box=970,2252,1268,2338 size=700x202
2026-12-02 07:58:10 UTC  CROP  P19 P19_c02.jpg scan_box=1264,2252,1564,2333 size=700x189
2026-12-02 08:00:07 UTC  READINGS  places=14 letters=27 seen_sha256=e9fa988ca2d9d362f031e21dee5da24b6718d718e9988e2ff02d1293f53331e9
2026-12-02 08:02:49 UTC  APPLY  places=14 changed=7 page_sha256=2754fcfa471a6f634a32becaf250f2c7ecbec7470ca728a66b9904c67fd1aa25 answers_sha256=9e9942a21dfe19f900b18afcd4769a4482cda5e56d1a49797dfe9bc1d92cde24 unknown_commands=0
2026-12-02 08:02:49 UTC  DONE  all conditions hold
2026-12-02 08:31:59 UTC  DONE  all conditions hold
```
