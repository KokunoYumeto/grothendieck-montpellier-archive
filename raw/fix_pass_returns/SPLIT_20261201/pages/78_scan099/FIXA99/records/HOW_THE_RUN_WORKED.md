# How the run worked: FIXA99_78_099

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA99_78_099

Page: cote 78, scan 99. Written by tools/done.py from out/progress.log, 2026-12-01 15:39:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 4 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 11 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 15:19:41 UTC  PLACES  places=16 pictures=6 his=0 placed_by_map=16
2026-12-01 15:20:00 UTC  CROP  P01 P01_c01.jpg scan_box=775,13,863,84 size=700x565
2026-12-01 15:20:00 UTC  CROP  P02 P02_c01.jpg scan_box=1335,22,1453,100 size=700x463
2026-12-01 15:20:00 UTC  CROP  P03 P03_c01.jpg scan_box=541,105,907,221 size=700x222
2026-12-01 15:20:00 UTC  CROP  P03 P03_c02.jpg scan_box=977,258,1224,359 size=700x286
2026-12-01 15:20:00 UTC  CROP  P04 P04_c01.jpg scan_box=1476,401,1639,478 size=700x331
2026-12-01 15:20:00 UTC  CROP  P05 P05_c01.jpg scan_box=481,489,673,570 size=700x295
2026-12-01 15:20:01 UTC  CROP  P06 P06_c01.jpg scan_box=1277,590,1395,664 size=700x439
2026-12-01 15:20:01 UTC  CROP  P09 P09_c01.jpg scan_box=710,706,795,818 size=531x700
2026-12-01 15:20:01 UTC  CROP  P10 P10_c01.jpg scan_box=938,702,1042,803 size=700x680
2026-12-01 15:20:01 UTC  CROP  P11 P11_c01.jpg scan_box=644,985,790,1060 size=700x360
2026-12-01 15:20:01 UTC  CROP  P12 P12_c01.jpg scan_box=1241,967,1439,1063 size=700x339
2026-12-01 15:20:01 UTC  CROP  P13 P13_c01.jpg scan_box=698,1188,836,1255 size=700x340
2026-12-01 15:20:01 UTC  CROP  P15 P15_c01.jpg scan_box=1047,1371,1316,1501 size=700x338
2026-12-01 15:20:01 UTC  CROP  P16 P16_c01.jpg scan_box=328,1518,528,1645 size=700x444
2026-12-01 15:20:02 UTC  CROP  P18 P18_c01.jpg scan_box=717,1815,936,1966 size=700x483
2026-12-01 15:20:02 UTC  CROP  P19 P19_c01.jpg scan_box=862,2110,963,2183 size=700x506
2026-12-01 15:20:02 UTC  CROP  P20 P20_c01.jpg scan_box=646,2262,856,2349 size=700x290
2026-12-01 15:20:02 UTC  CROP  P20 P20_c02.jpg scan_box=983,2256,1312,2350 size=700x200
2026-12-01 15:20:35 UTC  READINGS  places=16 letters=23 seen_sha256=cc125767d87ad69d7e974e90781b4873d21249e84df774615279f1645cea2ce3
2026-12-01 15:20:50 UTC  CROP  P13 P13_c02.jpg scan_box=800,492,930,568 size=700x409 on=G02
2026-12-01 15:20:51 UTC  CROP  P13 P13_c03.jpg scan_box=774,1195,842,1248 size=700x546
2026-12-01 15:20:51 UTC  CROP  P05 P05_c02.jpg scan_box=925,491,1145,600 size=700x347
2026-12-01 15:20:51 UTC  CROP  P11 P11_c02.jpg scan_box=857,717,940,789 size=700x607 on=G02
2026-12-01 15:20:51 UTC  CROP  P11 P11_c03.jpg scan_box=289,583,397,670 size=700x564 on=G02
2026-12-01 15:20:51 UTC  CROP  P16 P16_c02.jpg scan_box=373,1538,460,1625 size=700x700
2026-12-01 15:21:45 UTC  APPLY  places=16 changed=5 page_sha256=5da1ff51dd01d9cb48e6121018852fe4eca111ada364ff531a6275c3de1a2173 answers_sha256=c65e38b487244c4b2e43f00b33986685cdf71d9c85b8656410873883851fb7bc unknown_commands=0
2026-12-01 15:21:45 UTC  DONE  all conditions hold
2026-12-01 15:39:10 UTC  DONE  all conditions hold
```
