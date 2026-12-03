# How the run worked: Q157x5_45_157-5_229

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_45_157-5_229

Page: cote 157-5, scan 229. Written by tools/done.py from out/progress.log, 2026-12-03 16:05:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| mine | 11 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 16 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:46:20 UTC  PLACES  places=15 pictures=4 his=0 placed_by_map=28
2026-12-03 15:47:49 UTC  CROP  P01 P01_c01.jpg scan_box=1290,62,1653,172 size=700x212
2026-12-03 15:47:49 UTC  CROP  P03 P03_c01.jpg scan_box=408,278,495,362 size=700x676
2026-12-03 15:47:49 UTC  CROP  P04 P04_c01.jpg scan_box=650,363,898,489 size=700x356
2026-12-03 15:47:49 UTC  CROP  P06 P06_c01.jpg scan_box=1074,480,1331,564 size=700x229
2026-12-03 15:47:50 UTC  CROP  P09 P09_c01.jpg scan_box=887,721,1009,794 size=700x419
2026-12-03 15:47:50 UTC  CROP  P14 P14_c01.jpg scan_box=1245,1022,1384,1108 size=700x433
2026-12-03 15:47:50 UTC  CROP  P15 P15_c01.jpg scan_box=423,1199,654,1301 size=700x309
2026-12-03 15:47:50 UTC  CROP  P16 P16_c01.jpg scan_box=254,1306,573,1428 size=700x268
2026-12-03 15:47:50 UTC  CROP  P17 P17_c01.jpg scan_box=511,1512,682,1615 size=700x422
2026-12-03 15:47:51 UTC  CROP  P22 P22_c01.jpg scan_box=1323,1590,1582,1684 size=700x254
2026-12-03 15:47:51 UTC  CROP  P24 P24_c01.jpg scan_box=1524,1835,1675,1933 size=700x454 on=G04
2026-12-03 15:47:51 UTC  CROP  P24 P24_c02.jpg scan_box=207,2032,458,2142 size=700x307 on=G04
2026-12-03 15:47:51 UTC  CROP  P25 P25_c01.jpg scan_box=1303,1949,1592,2045 size=700x233 on=G04
2026-12-03 15:47:51 UTC  CROP  P26 P26_c01.jpg scan_box=446,2146,625,2239 size=700x364
2026-12-03 15:47:52 UTC  CROP  P27 P27_c01.jpg scan_box=914,2079,1082,2189 size=700x458
2026-12-03 15:47:52 UTC  CROP  P28 P28_c01.jpg scan_box=886,2139,1181,2276 size=700x325
2026-12-03 15:47:52 UTC  CROP  P28 P28_c02.jpg scan_box=1294,2134,1662,2242 size=700x205
2026-12-03 15:47:53 UTC  CROP  X01 X01_c01.jpg scan_box=559,979,785,1071 size=700x285 on=G02
2026-12-03 15:47:53 UTC  CROP  X02 X02_c01.jpg scan_box=616,2054,768,2142 size=700x405 on=G04
2026-12-03 15:50:39 UTC  READINGS  places=15 letters=15 seen_sha256=77657c80f51d9c51e43ba03faa6cb0a101be6dc1cd314e71d68f293d7e4dc88b
2026-12-03 15:54:33 UTC  CROP  X03 X03_c01.jpg scan_box=1042,595,1178,688 size=700x479 on=G02
2026-12-03 15:58:10 UTC  APPLY  places=15 changed=16 page_sha256=94c4e8714ff3bfcfe0dd62e63b1e4dbbc8948d68488042ec57ac0d27c9b64b8e answers_sha256=39cab3096de43f3259a11a70e36ea098d6c012ae124ade5f18e3a9b37b769501 unknown_commands=0
2026-12-03 15:58:10 UTC  DONE  all conditions hold
2026-12-03 16:05:10 UTC  DONE  all conditions hold
```
