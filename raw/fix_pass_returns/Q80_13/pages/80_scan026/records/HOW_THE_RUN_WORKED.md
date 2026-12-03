# How the run worked: Q80_13_80_026

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q80_13_80_026

Page: cote 80, scan 26. Written by tools/done.py from out/progress.log, 2026-12-03 18:24:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| mine | 10 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 8 |

Flags (out/flags.tsv): 9.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:13:28 UTC  PLACES  places=15 pictures=4 his=0 placed_by_map=16
2026-12-03 18:14:19 UTC  CROP  P01 P01_c01.jpg scan_box=306,48,427,123 size=700x434 on=G01
2026-12-03 18:14:20 UTC  CROP  P03 P03_c01.jpg scan_box=902,491,1266,624 size=700x256 on=page.jpg
2026-12-03 18:14:20 UTC  CROP  P04 P04_c01.jpg scan_box=293,927,513,1001 size=700x235 on=G03
2026-12-03 18:14:20 UTC  CROP  P05 P05_c01.jpg scan_box=826,1515,1270,1651 size=700x214 on=page.jpg
2026-12-03 18:14:21 UTC  CROP  P06 P06_c01.jpg scan_box=2016,39,2356,156 size=700x241 on=page.jpg
2026-12-03 18:14:21 UTC  CROP  P07 P07_c01.jpg scan_box=1976,215,2356,328 size=700x208 on=page.jpg
2026-12-03 18:14:22 UTC  CROP  P08 P08_c01.jpg scan_box=2020,319,2356,432 size=700x235 on=page.jpg
2026-12-03 18:14:22 UTC  CROP  P09 P09_c01.jpg scan_box=1992,515,2356,620 size=700x202 on=page.jpg
2026-12-03 18:14:22 UTC  CROP  P10 P10_c01.jpg scan_box=2056,611,2356,732 size=700x282 on=page.jpg
2026-12-03 18:14:23 UTC  CROP  P11 P11_c01.jpg scan_box=1944,731,2356,847 size=700x197 on=page.jpg
2026-12-03 18:14:23 UTC  CROP  P12 P12_c01.jpg scan_box=1607,942,2017,1053 size=700x190 on=G03
2026-12-03 18:14:24 UTC  CROP  P13 P13_c01.jpg scan_box=2016,939,2356,1043 size=700x214 on=page.jpg
2026-12-03 18:14:24 UTC  CROP  P14 P14_c01.jpg scan_box=2008,1051,2356,1143 size=700x185 on=page.jpg
2026-12-03 18:14:25 UTC  CROP  P15 P15_c01.jpg scan_box=2000,1347,2356,1471 size=700x244 on=page.jpg
2026-12-03 18:14:25 UTC  CROP  P16 P16_c01.jpg scan_box=2028,1443,2356,1567 size=700x265 on=page.jpg
2026-12-03 18:15:32 UTC  CROP  P03 P03_c02.jpg scan_box=1118,511,1242,592 size=700x457 on=page.jpg
2026-12-03 18:15:32 UTC  CROP  P05 P05_c02.jpg scan_box=998,1531,1234,1635 size=700x308 on=page.jpg
2026-12-03 18:16:07 UTC  READINGS  places=15 letters=15 seen_sha256=0a61a364650a887f86f88a713a9ca774c936b25cf8bee46e0f0168c2c442ea90
2026-12-03 18:18:34 UTC  APPLY  places=15 changed=15 page_sha256=31f6dd43fc73fe7d0aafb381e67a5c1aafc0918c67e0c7b4f62957f5e15518ce answers_sha256=9a30a4c1215781ef04f9b33a7c6e03ad4a8be67661e160b68d3039c8276f653a unknown_commands=0
2026-12-03 18:18:34 UTC  DONE  all conditions hold
2026-12-03 18:24:25 UTC  DONE  all conditions hold
```
