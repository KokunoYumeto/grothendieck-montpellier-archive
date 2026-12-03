# How the run worked: Q156x7_05_156-7_031

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_05_156-7_031

Page: cote 156-7, scan 31. Written by tools/done.py from out/progress.log, 2026-12-03 12:14:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 7 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 2 |
| PLAIN | 2 |
| SKELETON | 4 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 16 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 10 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:51:19 UTC  PLACES  places=20 pictures=5 his=0 placed_by_map=22
2026-12-03 11:52:06 UTC  CROP  P03 P03_c01.jpg scan_box=522,15,830,267 size=700x573 on=page.jpg
2026-12-03 11:52:06 UTC  CROP  P05 P05_c01.jpg scan_box=742,568,869,641 size=700x402
2026-12-03 11:52:06 UTC  CROP  P06 P06_c01.jpg scan_box=851,509,1194,608 size=700x202
2026-12-03 11:52:06 UTC  CROP  P07 P07_c01.jpg scan_box=1136,547,1519,611 size=700x117
2026-12-03 11:52:06 UTC  CROP  P08 P08_c01.jpg scan_box=306,702,444,761 size=700x299
2026-12-03 11:52:06 UTC  CROP  P09 P09_c01.jpg scan_box=475,676,611,732 size=700x288
2026-12-03 11:52:07 UTC  CROP  P10 P10_c01.jpg scan_box=325,794,613,868 size=700x180
2026-12-03 11:52:07 UTC  CROP  P11 P11_c01.jpg scan_box=364,898,588,975 size=700x241
2026-12-03 11:52:07 UTC  CROP  P12 P12_c01.jpg scan_box=1294,856,1430,925 size=700x355
2026-12-03 11:52:07 UTC  CROP  P13 P13_c01.jpg scan_box=666,1051,827,1126 size=700x326
2026-12-03 11:52:07 UTC  CROP  P15 P15_c01.jpg scan_box=711,1382,1545,1515 size=700x112
2026-12-03 11:52:07 UTC  CROP  P16 P16_c01.jpg scan_box=350,1609,439,1678 size=700x543
2026-12-03 11:52:08 UTC  CROP  P17 P17_c01.jpg scan_box=1549,1774,1653,1857 size=700x559
2026-12-03 11:52:08 UTC  CROP  P18 P18_c01.jpg scan_box=379,1909,680,2000 size=700x212
2026-12-03 11:52:08 UTC  CROP  P20 P20_c01.jpg scan_box=1252,1881,1422,1951 size=700x288
2026-12-03 11:52:08 UTC  CROP  P23 P23_c01.jpg scan_box=912,1973,1094,2035 size=700x238
2026-12-03 11:52:08 UTC  CROP  P24 P24_c01.jpg scan_box=1139,2056,1443,2168 size=700x258
2026-12-03 11:52:08 UTC  CROP  P24 P24_c02.jpg scan_box=1329,2154,1518,2277 size=700x456
2026-12-03 11:52:08 UTC  CROP  P26 P26_c01.jpg scan_box=45,952,281,1300 size=475x700 on=G03
2026-12-03 11:52:53 UTC  READINGS  places=20 letters=40 seen_sha256=047f2435c89d5f808c456b4b6e1d4e4a99eb731d1e56cb4e769938b190082377
2026-12-03 11:53:08 UTC  CROP  P13 P13_c02.jpg scan_box=355,1159,507,1249 size=700x414
2026-12-03 11:53:08 UTC  CROP  P24 P24_c03.jpg scan_box=1211,2164,1351,2252 size=700x440
2026-12-03 11:53:09 UTC  CROP  X01 X01_c01.jpg scan_box=1406,1767,1547,1844 size=700x382 on=G05
2026-12-03 11:54:39 UTC  APPLY  places=20 changed=8 page_sha256=3d95c87384a47a5b6241eb035ac4cfe1d07d9eee2acaaeb58c3fdc899542593b answers_sha256=030ab60434d740d2a18388f5846b702dc5b22bddd2913dd2619b0682f1d5e545 unknown_commands=0
2026-12-03 11:54:39 UTC  DONE  all conditions hold
2026-12-03 12:14:39 UTC  DONE  all conditions hold
```
