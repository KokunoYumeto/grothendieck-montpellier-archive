# How the run worked: Q157x2_20_157-2_098

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_20_157-2_098

Page: cote 157-2, scan 98. Written by tools/done.py from out/progress.log, 2026-12-03 15:22:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 4 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:13:38 UTC  PLACES  places=12 pictures=7 his=0 placed_by_map=25
2026-12-03 15:14:57 UTC  CROP  P03 P03_c01.jpg scan_box=217,481,381,552 size=700x303
2026-12-03 15:14:57 UTC  CROP  P05 P05_c01.jpg scan_box=1060,865,1330,935 size=700x181
2026-12-03 15:14:58 UTC  CROP  P06 P06_c01.jpg scan_box=1571,833,1674,916 size=700x564
2026-12-03 15:14:58 UTC  CROP  P08 P08_c01.jpg scan_box=1062,1248,1238,1317 size=700x274
2026-12-03 15:14:59 UTC  CROP  P10 P10_c01.jpg scan_box=819,1332,950,1423 size=700x486
2026-12-03 15:14:59 UTC  CROP  P11 P11_c01.jpg scan_box=282,1454,396,1517 size=700x387
2026-12-03 15:15:00 UTC  CROP  P15 P15_c01.jpg scan_box=1174,1463,1659,1519 size=700x81
2026-12-03 15:15:00 UTC  CROP  P21 P21_c01.jpg scan_box=1243,1857,1344,1916 size=700x409
2026-12-03 15:15:01 UTC  CROP  P22 P22_c01.jpg scan_box=175,2070,362,2122 size=700x195
2026-12-03 15:15:01 UTC  CROP  P23 P23_c01.jpg scan_box=1308,1989,1660,2087 size=700x195
2026-12-03 15:15:02 UTC  CROP  P25 P25_c01.jpg scan_box=233,2253,431,2336 size=700x293
2026-12-03 15:15:02 UTC  CROP  P28 P28_c01.jpg scan_box=14,846,414,1177 size=700x579
2026-12-03 15:15:03 UTC  CROP  X01 X01_c01.jpg scan_box=676,1570,844,1639 size=700x288 on=G05
2026-12-03 15:16:29 UTC  READINGS  places=12 letters=12 seen_sha256=802494e8fb87eb0b5caed0ec537364a695a07eb48650f46ebf0f06faa22217c4
2026-12-03 15:17:56 UTC  CROP  P15 P15_c02.jpg scan_box=1306,1453,1460,1512 size=700x268
2026-12-03 15:22:46 UTC  APPLY  places=12 changed=8 page_sha256=0680aeb36b02a46f91d66c06ebc1bfa0f0625aa1c89bb57d4d1502d567084efc answers_sha256=b08c291f5d6a5831a26dd22de38d956d15162fdb4b52ab807fe5f57b5c9a3122 unknown_commands=0
2026-12-03 15:22:47 UTC  DONE  all conditions hold
```
