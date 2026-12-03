# How the run worked: Q157x5_23_157-5_117

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_23_157-5_117

Page: cote 157-5, scan 117. Written by tools/done.py from out/progress.log, 2026-12-03 16:25:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 3 |
| low | 5 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:59:40 UTC  PLACES  places=14 pictures=3 his=0 placed_by_map=25
2026-12-03 16:01:01 UTC  CROP  P02 P02_c01.jpg scan_box=762,379,984,466 size=700x274
2026-12-03 16:01:02 UTC  CROP  P04 P04_c01.jpg scan_box=594,591,776,687 size=700x369
2026-12-03 16:01:02 UTC  CROP  P06 P06_c01.jpg scan_box=1122,783,1208,852 size=700x562
2026-12-03 16:01:02 UTC  CROP  P08 P08_c01.jpg scan_box=550,936,637,1038 size=597x700
2026-12-03 16:01:02 UTC  CROP  P10 P10_c01.jpg scan_box=697,984,1196,1117 size=700x187
2026-12-03 16:01:03 UTC  CROP  P15 P15_c01.jpg scan_box=1114,1317,1228,1427 size=700x675
2026-12-03 16:01:03 UTC  CROP  P18 P18_c01.jpg scan_box=1203,1477,1604,1605 size=700x223
2026-12-03 16:01:03 UTC  CROP  P19 P19_c01.jpg scan_box=1145,1742,1347,1856 size=700x395
2026-12-03 16:01:03 UTC  CROP  P20 P20_c01.jpg scan_box=1513,1704,1654,1831 size=700x630
2026-12-03 16:01:03 UTC  CROP  P22 P22_c01.jpg scan_box=1392,1920,1657,2005 size=700x225
2026-12-03 16:01:04 UTC  CROP  P23 P23_c01.jpg scan_box=518,2093,603,2204 size=536x700
2026-12-03 16:01:04 UTC  CROP  P23 P23_c02.jpg scan_box=634,2049,951,2172 size=700x272
2026-12-03 16:01:04 UTC  CROP  P24 P24_c01.jpg scan_box=518,2168,679,2257 size=700x387
2026-12-03 16:01:04 UTC  CROP  P25 P25_c01.jpg scan_box=371,2250,1004,2335 size=700x94
2026-12-03 16:01:05 UTC  CROP  P26 P26_c01.jpg scan_box=30,1766,385,2316 size=452x700 on=G03
2026-12-03 16:03:47 UTC  CROP  P10 P10_c02.jpg scan_box=856,1008,1018,1123 size=700x497
2026-12-03 16:04:51 UTC  READINGS  places=14 letters=14 seen_sha256=abbafd9953b41145df2b294c98a7ee4c9d323ae4393c1a91c65184e0ffad0fdf
2026-12-03 16:06:25 UTC  CROP  X01 X01_c01.jpg scan_box=870,243,1242,387 size=700x271 on=G01
2026-12-03 16:07:02 UTC  APPLY  places=14 changed=8 page_sha256=5402f97c3ff4ed1e42c514cb5d74e740d3a44c83b81b2b1ec635c41b94076e64 answers_sha256=22dfed8f0f803fdbdff29aef5406eea6017926c90de71bc1b692b6d0b078b96c unknown_commands=0
2026-12-03 16:07:03 UTC  DONE  all conditions hold
2026-12-03 16:25:38 UTC  DONE  all conditions hold
```
