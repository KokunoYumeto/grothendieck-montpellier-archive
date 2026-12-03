# How the run worked: Q156x9_19_156-9_094

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_19_156-9_094

Page: cote 156-9, scan 94. Written by tools/done.py from out/progress.log, 2026-12-03 14:21:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 9 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 14 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:14:32 UTC  PLACES  places=19 pictures=5 his=0 placed_by_map=24
2026-12-03 14:15:47 UTC  CROP  P01 P01_c01.jpg scan_box=612,76,973,185 size=700x211
2026-12-03 14:15:48 UTC  CROP  P02 P02_c01.jpg scan_box=507,298,833,395 size=700x208
2026-12-03 14:15:48 UTC  CROP  P03 P03_c01.jpg scan_box=916,515,1015,597 size=700x580
2026-12-03 14:15:48 UTC  CROP  P07 P07_c01.jpg scan_box=686,703,1137,787 size=700x130
2026-12-03 14:15:49 UTC  CROP  P11 P11_c01.jpg scan_box=302,996,697,1109 size=700x200
2026-12-03 14:15:49 UTC  CROP  P13 P13_c01.jpg scan_box=553,1381,1005,1473 size=700x142
2026-12-03 14:15:50 UTC  CROP  P14 P14_c01.jpg scan_box=977,1494,1062,1555 size=700x502
2026-12-03 14:15:50 UTC  CROP  P15 P15_c01.jpg scan_box=655,1655,1035,1738 size=700x153
2026-12-03 14:15:50 UTC  CROP  P15 P15_c02.jpg scan_box=1302,1617,1643,1744 size=700x261
2026-12-03 14:15:51 UTC  CROP  P16 P16_c01.jpg scan_box=1279,1742,1389,1892 size=513x700
2026-12-03 14:15:51 UTC  CROP  P17 P17_c01.jpg scan_box=681,1852,1012,1927 size=700x159
2026-12-03 14:15:52 UTC  CROP  P18 P18_c01.jpg scan_box=296,1957,809,2048 size=700x124
2026-12-03 14:15:52 UTC  CROP  P19 P19_c01.jpg scan_box=694,2007,1054,2112 size=700x204
2026-12-03 14:15:52 UTC  CROP  P19 P19_c02.jpg scan_box=1346,1982,1672,2111 size=700x277
2026-12-03 14:15:53 UTC  CROP  P20 P20_c01.jpg scan_box=312,2150,658,2242 size=700x186
2026-12-03 14:15:53 UTC  CROP  P21 P21_c01.jpg scan_box=919,2206,1011,2273 size=700x510
2026-12-03 14:15:53 UTC  CROP  P22 P22_c01.jpg scan_box=1318,2163,1663,2263 size=700x203
2026-12-03 14:15:54 UTC  CROP  P23 P23_c01.jpg scan_box=277,2268,418,2345 size=700x382
2026-12-03 14:15:54 UTC  CROP  P24 P24_c01.jpg scan_box=499,2259,863,2342 size=700x160
2026-12-03 14:15:55 UTC  CROP  P25 P25_c01.jpg scan_box=1014,23,1645,307 size=700x315 on=page.jpg
2026-12-03 14:15:55 UTC  CROP  P26 P26_c01.jpg scan_box=11,901,475,1444 size=598x700 on=page.jpg
2026-12-03 14:15:55 UTC  CROP  P26 P26_c02.jpg scan_box=11,1236,423,1740 size=572x700 on=page.jpg
2026-12-03 14:17:12 UTC  READINGS  places=19 letters=35 seen_sha256=9a260c4f7a5567c6d2430afcbc87e9bcc87712e4310e4999c32a1dbcd488842d
2026-12-03 14:19:43 UTC  CROP  P26 P26_c03.jpg scan_box=84,1139,249,1308 size=683x700 on=G03
2026-12-03 14:19:44 UTC  CROP  P26 P26_c04.jpg scan_box=8,1386,148,1569 size=536x700 on=G04
2026-12-03 14:21:08 UTC  APPLY  places=19 changed=14 page_sha256=cd10f7e2d578a00a4f0a7f2301c66c1a764edd2aab4e035a9e29aec7daf150cd answers_sha256=b157f1606b75aadef63ad247054c276eee7ce6176f139218b4e854822cdefb07 unknown_commands=0
2026-12-03 14:21:08 UTC  DONE  all conditions hold
```
