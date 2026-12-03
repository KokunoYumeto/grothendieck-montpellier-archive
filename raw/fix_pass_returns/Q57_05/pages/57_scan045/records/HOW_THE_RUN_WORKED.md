# How the run worked: Q57_05_57_045

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_05_57_045

Page: cote 57, scan 45. Written by tools/done.py from out/progress.log, 2026-12-03 15:09:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 2 |
| SKELETON | 6 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 12 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 14 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:02:16 UTC  PLACES  places=20 pictures=6 his=0 placed_by_map=24
2026-12-03 15:03:35 UTC  CROP  P01 P01_c01.jpg scan_box=495,173,669,237 size=700x257
2026-12-03 15:03:35 UTC  CROP  P02 P02_c01.jpg scan_box=795,251,1326,333 size=700x108
2026-12-03 15:03:36 UTC  CROP  P02 P02_c02.jpg scan_box=1303,318,1531,384 size=700x203
2026-12-03 15:03:36 UTC  CROP  P03 P03_c01.jpg scan_box=30,274,372,639 size=656x700
2026-12-03 15:03:37 UTC  CROP  P04 P04_c01.jpg scan_box=941,331,1148,395 size=700x216
2026-12-03 15:03:37 UTC  CROP  P05 P05_c01.jpg scan_box=319,396,967,453 size=700x62
2026-12-03 15:03:38 UTC  CROP  P06 P06_c01.jpg scan_box=407,533,700,600 size=700x160
2026-12-03 15:03:38 UTC  CROP  P07 P07_c01.jpg scan_box=1430,766,1499,833 size=700x680
2026-12-03 15:03:39 UTC  CROP  P08 P08_c01.jpg scan_box=959,853,1282,929 size=700x165
2026-12-03 15:03:39 UTC  CROP  P10 P10_c01.jpg scan_box=1228,976,1448,1048 size=700x229
2026-12-03 15:03:39 UTC  CROP  P11 P11_c01.jpg scan_box=1123,1080,1476,1144 size=700x127
2026-12-03 15:03:40 UTC  CROP  P12 P12_c01.jpg scan_box=373,1135,973,1248 size=700x132
2026-12-03 15:03:41 UTC  CROP  P15 P15_c01.jpg scan_box=661,1246,872,1321 size=700x249
2026-12-03 15:03:41 UTC  CROP  P17 P17_c01.jpg scan_box=889,1297,1101,1362 size=700x215
2026-12-03 15:03:42 UTC  CROP  P20 P20_c01.jpg scan_box=393,1643,609,1703 size=700x194
2026-12-03 15:03:42 UTC  CROP  P21 P21_c01.jpg scan_box=890,1782,1206,1853 size=700x157
2026-12-03 15:03:43 UTC  CROP  P21 P21_c02.jpg scan_box=483,1986,907,2082 size=700x158
2026-12-03 15:03:43 UTC  CROP  P22 P22_c01.jpg scan_box=814,2069,896,2133 size=700x546
2026-12-03 15:03:44 UTC  CROP  P23 P23_c01.jpg scan_box=892,2069,1177,2133 size=700x157
2026-12-03 15:03:44 UTC  CROP  P24 P24_c01.jpg scan_box=1453,2060,1654,2138 size=700x272
2026-12-03 15:03:44 UTC  CROP  P25 P25_c01.jpg scan_box=39,265,413,639 size=700x700 on=G01
2026-12-03 15:03:45 UTC  CROP  P26 P26_c01.jpg scan_box=45,1423,393,1709 size=700x575 on=page.jpg
2026-12-03 15:05:24 UTC  READINGS  places=20 letters=40 seen_sha256=848b14ea9eaae14ab63beb5f1b0d26f675d763b5ee21d7f400aa71b10cfadad2
2026-12-03 15:06:46 UTC  CROP  P26 P26_c02.jpg scan_box=0,1613,419,2040 size=687x700 on=page.jpg
2026-12-03 15:07:38 UTC  CROP  X01 X01_c01.jpg scan_box=890,2068,1345,2139 size=700x109 on=G05
2026-12-03 15:09:29 UTC  APPLY  places=20 changed=7 page_sha256=ab15daa8d64ccc06d04b2bc42cb128d8ab9ec90e3a3db2cb91b866aabd529ecd answers_sha256=85cd6ddd0c79d43f0ce7b80ee9d7bf3e83484bb75463cc5f5cdac4c63284e163 unknown_commands=0
2026-12-03 15:09:29 UTC  DONE  all conditions hold
```
