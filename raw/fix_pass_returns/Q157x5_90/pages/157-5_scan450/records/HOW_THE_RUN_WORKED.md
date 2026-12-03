# How the run worked: Q157x5_90_157-5_450

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_90_157-5_450

Page: cote 157-5, scan 450. Written by tools/done.py from out/progress.log, 2026-12-03 15:17:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 9 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 7 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 8 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:09:46 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=22
2026-12-03 15:10:55 UTC  CROP  P01 P01_c01.jpg scan_box=158,51,659,140 size=700x124
2026-12-03 15:10:55 UTC  CROP  P03 P03_c01.jpg scan_box=732,93,1336,208 size=700x133
2026-12-03 15:10:55 UTC  CROP  P05 P05_c01.jpg scan_box=261,329,661,461 size=700x231
2026-12-03 15:10:56 UTC  CROP  P09 P09_c01.jpg scan_box=532,621,854,746 size=700x272
2026-12-03 15:10:56 UTC  CROP  P12 P12_c01.jpg scan_box=1082,797,1578,965 size=700x237
2026-12-03 15:10:56 UTC  CROP  P13 P13_c01.jpg scan_box=221,1023,884,1254 size=700x244
2026-12-03 15:10:57 UTC  CROP  P15 P15_c01.jpg scan_box=667,1458,992,1562 size=700x224
2026-12-03 15:10:57 UTC  CROP  P16 P16_c01.jpg scan_box=572,1628,890,1765 size=700x302
2026-12-03 15:10:57 UTC  CROP  P17 P17_c01.jpg scan_box=304,1900,506,1990 size=700x312
2026-12-03 15:10:57 UTC  CROP  P18 P18_c01.jpg scan_box=977,1804,1260,1911 size=700x265
2026-12-03 15:10:57 UTC  CROP  P19 P19_c01.jpg scan_box=833,2000,1059,2121 size=700x375
2026-12-03 15:10:58 UTC  CROP  P21 P21_c01.jpg scan_box=421,2251,626,2341 size=700x307
2026-12-03 15:10:58 UTC  CROP  P22 P22_c01.jpg scan_box=856,2205,1265,2307 size=700x175
2026-12-03 15:11:55 UTC  CROP  P16 P16_c02.jpg scan_box=749,1645,850,1747 size=693x700
2026-12-03 15:11:55 UTC  CROP  P03 P03_c02.jpg scan_box=829,100,964,208 size=700x560
2026-12-03 15:12:24 UTC  READINGS  places=13 letters=13 seen_sha256=8d949afd9afa1deaeb92aee6196da766c22ca41085859004840073b17f093375
2026-12-03 15:13:58 UTC  CROP  P01 P01_c02.jpg scan_box=447,61,634,129 size=700x255
2026-12-03 15:13:58 UTC  CROP  P03 P03_c03.jpg scan_box=1119,121,1218,205 size=700x594
2026-12-03 15:13:59 UTC  CROP  X01 X01_c01.jpg scan_box=1007,705,1630,820 size=700x129 on=G02
2026-12-03 15:17:29 UTC  APPLY  places=13 changed=10 page_sha256=3b60ba3da50203a692186f80200f9acd9835ae53f2e775570db855e8eb58daf8 answers_sha256=9b0291923f7d128435b8ea49dbc9685d1dfe090cf16d21df94d4bc1a40a67241 unknown_commands=0
2026-12-03 15:17:29 UTC  DONE  all conditions hold
```
