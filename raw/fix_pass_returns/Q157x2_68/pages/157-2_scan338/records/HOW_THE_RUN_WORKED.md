# How the run worked: Q157x2_68_157-2_338

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_68_157-2_338

Page: cote 157-2, scan 338. Written by tools/done.py from out/progress.log, 2026-12-03 18:15:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 3 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:10:05 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=20
2026-12-03 18:10:50 UTC  CROP  P01 P01_c01.jpg scan_box=1098,267,1337,343 size=700x223
2026-12-03 18:10:50 UTC  CROP  P02 P02_c01.jpg scan_box=1063,380,1164,456 size=700x527
2026-12-03 18:10:50 UTC  CROP  P04 P04_c01.jpg scan_box=1209,545,1471,640 size=700x254
2026-12-03 18:10:50 UTC  CROP  P06 P06_c01.jpg scan_box=652,1129,1049,1301 size=700x303
2026-12-03 18:10:51 UTC  CROP  P06 P06_c02.jpg scan_box=685,1291,984,1432 size=700x330
2026-12-03 18:10:51 UTC  CROP  P07 P07_c01.jpg scan_box=500,1540,674,1627 size=700x350
2026-12-03 18:10:51 UTC  CROP  P09 P09_c01.jpg scan_box=533,1605,1265,1719 size=700x109
2026-12-03 18:10:51 UTC  CROP  P10 P10_c01.jpg scan_box=516,1888,751,2053 size=700x491
2026-12-03 18:10:51 UTC  CROP  P10 P10_c02.jpg scan_box=732,1874,970,2046 size=700x506
2026-12-03 18:10:52 UTC  CROP  P13 P13_c01.jpg scan_box=716,2055,803,2111 size=700x451
2026-12-03 18:10:52 UTC  CROP  P14 P14_c01.jpg scan_box=1165,2043,1438,2119 size=700x195
2026-12-03 18:10:52 UTC  CROP  P16 P16_c01.jpg scan_box=603,2121,1238,2217 size=700x106
2026-12-03 18:10:52 UTC  CROP  P18 P18_c01.jpg scan_box=1323,2246,1601,2299 size=700x133
2026-12-03 18:10:52 UTC  CROP  P19 P19_c01.jpg scan_box=378,2284,675,2354 size=700x165
2026-12-03 18:10:53 UTC  CROP  P20 P20_c01.jpg scan_box=739,2288,888,2344 size=700x263
2026-12-03 18:11:13 UTC  CROP  P18 P18_c02.jpg scan_box=1314,2213,1612,2268 size=700x129
2026-12-03 18:12:07 UTC  READINGS  places=13 letters=13 seen_sha256=3050399a41d4d23b9a22fa10effb119881f92063552f1cfb9bb54ddc90ba9e43
2026-12-03 18:13:21 UTC  CROP  P04 P04_c02.jpg scan_box=290,601,396,684 size=700x548
2026-12-03 18:13:21 UTC  CROP  P20 P20_c02.jpg scan_box=810,2289,900,2340 size=700x397
2026-12-03 18:15:21 UTC  APPLY  places=13 changed=10 page_sha256=07e1bf26ee0eb0010c8cfcff60baa90cc83f1b3e515dde0e7e52fd854c7a9a10 answers_sha256=b4319c45d98172303ac6b68399f12bb1a68cadd7f843728dd80c13df5e45d631 unknown_commands=0
2026-12-03 18:15:21 UTC  DONE  all conditions hold
```
