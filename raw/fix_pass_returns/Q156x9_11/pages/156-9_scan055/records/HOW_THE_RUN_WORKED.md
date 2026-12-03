# How the run worked: Q156x9_11_156-9_055

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_11_156-9_055

Page: cote 156-9, scan 55. Written by tools/done.py from out/progress.log, 2026-12-03 13:10:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 9 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 13 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:56:56 UTC  PLACES  places=18 pictures=6 his=0 placed_by_map=19
2026-12-03 12:57:50 UTC  CROP  P01 P01_c01.jpg scan_box=225,121,425,248 size=700x444
2026-12-03 12:57:50 UTC  CROP  P02 P02_c01.jpg scan_box=239,238,421,355 size=700x450
2026-12-03 12:57:51 UTC  CROP  P04 P04_c01.jpg scan_box=348,638,511,714 size=700x326
2026-12-03 12:57:51 UTC  CROP  P05 P05_c01.jpg scan_box=1140,638,1484,718 size=700x163
2026-12-03 12:57:51 UTC  CROP  P06 P06_c01.jpg scan_box=266,853,467,929 size=700x265
2026-12-03 12:57:51 UTC  CROP  P07 P07_c01.jpg scan_box=571,838,850,912 size=700x186
2026-12-03 12:57:51 UTC  CROP  P08 P08_c01.jpg scan_box=1078,820,1156,894 size=700x664
2026-12-03 12:57:51 UTC  CROP  P09 P09_c01.jpg scan_box=482,938,704,1047 size=700x344
2026-12-03 12:57:51 UTC  CROP  P10 P10_c01.jpg scan_box=1117,1168,1230,1238 size=700x434
2026-12-03 12:57:52 UTC  CROP  P10 P10_c02.jpg scan_box=1243,1176,1623,1288 size=700x206
2026-12-03 12:57:52 UTC  CROP  P11 P11_c01.jpg scan_box=1042,1229,1136,1306 size=700x573
2026-12-03 12:57:52 UTC  CROP  P12 P12_c01.jpg scan_box=1152,1231,1271,1295 size=700x376
2026-12-03 12:57:52 UTC  CROP  P13 P13_c01.jpg scan_box=1398,1230,1493,1286 size=700x413
2026-12-03 12:57:52 UTC  CROP  P14 P14_c01.jpg scan_box=689,1437,779,1490 size=700x412
2026-12-03 12:57:52 UTC  CROP  P15 P15_c01.jpg scan_box=292,1641,403,1739 size=700x618
2026-12-03 12:57:53 UTC  CROP  P15 P15_c02.jpg scan_box=512,1637,994,1785 size=700x215
2026-12-03 12:57:53 UTC  CROP  P16 P16_c01.jpg scan_box=827,1924,1026,2022 size=700x345
2026-12-03 12:57:53 UTC  CROP  P16 P16_c02.jpg scan_box=1359,1975,1472,2036 size=700x378
2026-12-03 12:57:53 UTC  CROP  P17 P17_c01.jpg scan_box=982,2040,1074,2119 size=700x601
2026-12-03 12:57:53 UTC  CROP  P18 P18_c01.jpg scan_box=715,2229,818,2282 size=700x360
2026-12-03 12:57:53 UTC  CROP  P19 P19_c01.jpg scan_box=912,2228,1010,2277 size=700x350
2026-12-03 12:58:52 UTC  CROP  P16 P16_c03.jpg scan_box=1091,1873,1370,2019 size=700x366
2026-12-03 12:59:28 UTC  READINGS  places=18 letters=34 seen_sha256=3afaa4dbcbf1d3937f5171616dfc52f05fc88b9ff6406ce90cb135268d7f879d
2026-12-03 13:02:52 UTC  APPLY  places=18 changed=13 page_sha256=cb1f4aafdc3cdc30ef90e43042a7e38aef83c7f8788b5f6c9f5872e61d6c2c7f answers_sha256=b6c96dcf8568e8cd1ebb719d1265c527ffb8481cca37cee484e9c2bbe299d2eb unknown_commands=0
2026-12-03 13:02:52 UTC  DONE  all conditions hold
2026-12-03 13:10:39 UTC  DONE  all conditions hold
```
