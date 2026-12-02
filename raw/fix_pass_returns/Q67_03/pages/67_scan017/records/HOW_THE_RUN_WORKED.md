# How the run worked: Q67_03_67_017

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q67_03_67_017

Page: cote 67, scan 17. Written by tools/done.py from out/progress.log, 2026-12-02 13:17:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 3 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 1 |
| PLAIN | 1 |
| SKELETON | 4 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 10 |
| low | 4 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:36:55 UTC  PLACES  places=17 pictures=9 his=0 placed_by_map=44
2026-12-02 12:37:37 UTC  CROP  P05 P05_c01.jpg scan_box=528,258,731,329 size=700x245
2026-12-02 12:37:38 UTC  CROP  P06 P06_c01.jpg scan_box=1620,273,1667,319 size=700x685
2026-12-02 12:37:39 UTC  CROP  P07 P07_c01.jpg scan_box=541,314,601,384 size=600x700
2026-12-02 12:37:39 UTC  CROP  P12 P12_c01.jpg scan_box=927,751,1000,824 size=700x700
2026-12-02 12:37:40 UTC  CROP  P13 P13_c01.jpg scan_box=1357,758,1463,821 size=700x416
2026-12-02 12:37:40 UTC  CROP  P15 P15_c01.jpg scan_box=573,862,698,939 size=700x431
2026-12-02 12:37:41 UTC  CROP  P17 P17_c01.jpg scan_box=1424,895,1546,971 size=700x436
2026-12-02 12:37:41 UTC  CROP  P25 P25_c01.jpg scan_box=1440,1122,1573,1180 size=700x305
2026-12-02 12:37:42 UTC  CROP  P26 P26_c01.jpg scan_box=852,1186,947,1236 size=700x368
2026-12-02 12:37:42 UTC  CROP  P27 P27_c01.jpg scan_box=1045,1148,1130,1236 size=676x700
2026-12-02 12:37:43 UTC  CROP  P30 P30_c01.jpg scan_box=540,1308,844,1368 size=700x138
2026-12-02 12:37:44 UTC  CROP  P34 P34_c01.jpg scan_box=1386,1400,1579,1465 size=700x236
2026-12-02 12:37:44 UTC  CROP  P36 P36_c01.jpg scan_box=287,1582,346,1627 size=700x534
2026-12-02 12:37:45 UTC  CROP  P41 P41_c01.jpg scan_box=1205,1758,1406,1844 size=700x300
2026-12-02 12:37:46 UTC  CROP  P42 P42_c01.jpg scan_box=1443,1911,1643,1961 size=700x175
2026-12-02 12:37:46 UTC  CROP  P43 P43_c01.jpg scan_box=1369,2015,1566,2060 size=700x160
2026-12-02 12:37:47 UTC  CROP  P44 P44_c01.jpg scan_box=1303,2049,1475,2114 size=700x265
2026-12-02 12:39:00 UTC  READINGS  places=17 letters=32 seen_sha256=ca4935e39eb5f05037e56b11a8f29ac68f8a42ba315e588bacb382c54a09363f
2026-12-02 12:41:18 UTC  APPLY  places=17 changed=8 page_sha256=222a96aca1541f16aca92e0171e7c13ed64c139f1f62dbb40ec46d400436f77e answers_sha256=26bd615b0f658d9bc4f9b66555ec85d2d716e2ab51bf3c23d074e2d84db69c5c unknown_commands=0
2026-12-02 12:41:18 UTC  DONE  all conditions hold
2026-12-02 13:17:40 UTC  DONE  all conditions hold
```
