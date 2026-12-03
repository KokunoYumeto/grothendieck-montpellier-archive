# How the run worked: Q156x5_01_156-5_046

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x5_01_156-5_046

Page: cote 156-5, scan 46. Written by tools/done.py from out/progress.log, 2026-12-03 12:28:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 2 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SKELETON | 4 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 10 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:49:59 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=15
2026-12-03 11:51:15 UTC  CROP  P01 P01_c01.jpg scan_box=676,101,804,172 size=700x388
2026-12-03 11:51:15 UTC  CROP  P02 P02_c01.jpg scan_box=1421,177,1655,299 size=700x365
2026-12-03 11:51:15 UTC  CROP  P03 P03_c01.jpg scan_box=1149,312,1620,444 size=700x196
2026-12-03 11:51:15 UTC  CROP  P04 P04_c01.jpg scan_box=1351,422,1616,529 size=700x283
2026-12-03 11:51:15 UTC  CROP  P05 P05_c01.jpg scan_box=644,555,722,639 size=650x700
2026-12-03 11:51:15 UTC  CROP  P06 P06_c01.jpg scan_box=1095,539,1166,608 size=700x680
2026-12-03 11:51:16 UTC  CROP  P07 P07_c01.jpg scan_box=281,668,626,774 size=700x215
2026-12-03 11:51:16 UTC  CROP  P09 P09_c01.jpg scan_box=542,783,879,876 size=700x193
2026-12-03 11:51:16 UTC  CROP  P10 P10_c01.jpg scan_box=493,1193,964,1538 size=700x513
2026-12-03 11:51:16 UTC  CROP  P11 P11_c01.jpg scan_box=1082,1759,1435,1864 size=700x208
2026-12-03 11:51:16 UTC  CROP  P11 P11_c02.jpg scan_box=568,1768,1083,1890 size=700x166
2026-12-03 11:51:16 UTC  CROP  P13 P13_c01.jpg scan_box=1421,1864,1532,1944 size=700x505
2026-12-03 11:51:16 UTC  CROP  P14 P14_c01.jpg scan_box=933,2115,1317,2267 size=700x277
2026-12-03 11:51:17 UTC  CROP  P14 P14_c02.jpg scan_box=1138,1970,1298,2030 size=700x262
2026-12-03 11:51:17 UTC  CROP  P15 P15_c01.jpg scan_box=292,2102,408,2205 size=700x622
2026-12-03 11:51:17 UTC  CROP  P17 P17_c01.jpg scan_box=1089,706,1650,916 size=700x262 on=G03
2026-12-03 11:51:17 UTC  CROP  P18 P18_c01.jpg scan_box=15,497,229,695 size=700x648 on=G02
2026-12-03 11:52:15 UTC  CROP  P02 P02_c02.jpg scan_box=601,177,1302,254 size=700x77
2026-12-03 11:52:15 UTC  CROP  P17 P17_c02.jpg scan_box=925,826,1388,907 size=700x122 on=G03
2026-12-03 11:52:48 UTC  READINGS  places=17 letters=33 seen_sha256=af0a70880477dff5f3b1b41a6ac84dfd046e5cdb20e6b10e0250c28e5ef1373f
2026-12-03 11:54:01 UTC  CROP  P10 P10_c02.jpg scan_box=973,1283,1464,1417 size=700x191
2026-12-03 11:55:13 UTC  APPLY  places=17 changed=5 page_sha256=ff357fc20579f5e2c0eca3089350c27d0069df69d889fc05872483d8fdd21c5b answers_sha256=f5425bb065ebc150d118157c2f7b170d1580c51699bbbae64d00f4a5758d6e64 unknown_commands=0
2026-12-03 11:55:13 UTC  DONE  all conditions hold
2026-12-03 12:28:13 UTC  DONE  all conditions hold
```
