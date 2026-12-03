# How the run worked: Q156x7_15_156-7_081

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_15_156-7_081

Page: cote 156-7, scan 81. Written by tools/done.py from out/progress.log, 2026-12-03 12:01:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 1 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 12 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:55:31 UTC  PLACES  places=16 pictures=6 his=1 placed_by_map=18
2026-12-03 11:56:52 UTC  CROP  P04 P04_c01.jpg scan_box=882,173,1198,258 size=700x188
2026-12-03 11:56:52 UTC  CROP  P05 P05_c01.jpg scan_box=953,398,1137,472 size=700x282
2026-12-03 11:56:53 UTC  CROP  P06 P06_c01.jpg scan_box=1177,401,1365,472 size=700x264
2026-12-03 11:56:53 UTC  CROP  P07 P07_c01.jpg scan_box=1176,536,1363,637 size=700x378
2026-12-03 11:56:53 UTC  CROP  P08 P08_c01.jpg scan_box=255,794,468,894 size=700x329
2026-12-03 11:56:53 UTC  CROP  P08 P08_c02.jpg scan_box=521,765,846,890 size=700x269
2026-12-03 11:56:53 UTC  CROP  P08 P08_c03.jpg scan_box=1276,726,1664,855 size=700x233 on=page.jpg
2026-12-03 11:56:53 UTC  CROP  P09 P09_c01.jpg scan_box=269,905,476,1014 size=700x369
2026-12-03 11:56:54 UTC  CROP  P09 P09_c02.jpg scan_box=565,872,815,971 size=700x277
2026-12-03 11:56:54 UTC  CROP  P09 P09_c03.jpg scan_box=926,860,1115,961 size=700x374
2026-12-03 11:56:54 UTC  CROP  P10 P10_c01.jpg scan_box=858,983,1085,1067 size=700x259
2026-12-03 11:56:54 UTC  CROP  P11 P11_c01.jpg scan_box=630,1065,719,1177 size=556x700
2026-12-03 11:56:54 UTC  CROP  P12 P12_c01.jpg scan_box=285,1562,481,1637 size=700x268
2026-12-03 11:56:54 UTC  CROP  P13 P13_c01.jpg scan_box=283,1630,376,1711 size=700x610
2026-12-03 11:56:54 UTC  CROP  P14 P14_c01.jpg scan_box=339,1777,892,1894 size=700x148
2026-12-03 11:56:55 UTC  CROP  P15 P15_c01.jpg scan_box=298,2073,432,2165 size=700x481 on=G06
2026-12-03 11:56:55 UTC  CROP  P16 P16_c01.jpg scan_box=567,2138,898,2232 size=700x199 on=G06
2026-12-03 11:56:55 UTC  CROP  P17 P17_c01.jpg scan_box=446,2233,779,2322 size=700x187
2026-12-03 11:56:55 UTC  CROP  P18 P18_c01.jpg scan_box=1097,2242,1214,2321 size=700x473
2026-12-03 11:56:55 UTC  CROP  P19 P19_c01.jpg scan_box=19,1967,315,2197 size=700x544 on=G06
2026-12-03 11:59:08 UTC  READINGS  places=16 letters=31 seen_sha256=7f4a22f3bdcab3db977f1ea15b615f946ff7c1d3f4b3809405c8bc2a58dfd366
2026-12-03 12:00:03 UTC  CROP  P12 P12_c02.jpg scan_box=590,1474,1109,1587 size=700x152
2026-12-03 12:01:12 UTC  APPLY  places=16 changed=9 page_sha256=77976f9c79bcd9cfed753401222b69edd978983faee487958d0f293c6ea06be1 answers_sha256=7c3c07216e07206ca364dbd1283ca9e5a10f9680e3ff71d4e25c7e6f07044299 unknown_commands=0
2026-12-03 12:01:12 UTC  DONE  all conditions hold
```
