# How the run worked: Q157x4_10_157-4_049

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_10_157-4_049

Page: cote 157-4, scan 49. Written by tools/done.py from out/progress.log, 2026-12-03 16:14:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| low | 4 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:06:56 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=20
2026-12-03 16:08:18 UTC  CROP  P01 P01_c01.jpg scan_box=1111,178,1408,267 size=700x210
2026-12-03 16:08:18 UTC  CROP  P02 P02_c01.jpg scan_box=457,399,538,482 size=683x700
2026-12-03 16:08:19 UTC  CROP  P03 P03_c01.jpg scan_box=856,1041,1114,1124 size=700x225
2026-12-03 16:08:19 UTC  CROP  P05 P05_c01.jpg scan_box=1173,1212,1321,1299 size=700x411
2026-12-03 16:08:19 UTC  CROP  P07 P07_c01.jpg scan_box=681,1446,1135,1527 size=700x125
2026-12-03 16:08:19 UTC  CROP  P10 P10_c01.jpg scan_box=773,1557,974,1670 size=700x394
2026-12-03 16:08:19 UTC  CROP  P12 P12_c01.jpg scan_box=848,1649,1129,1767 size=700x294
2026-12-03 16:08:20 UTC  CROP  P12 P12_c02.jpg scan_box=1129,1641,1525,1736 size=700x168
2026-12-03 16:08:20 UTC  CROP  P13 P13_c01.jpg scan_box=1112,1722,1425,1824 size=700x228
2026-12-03 16:08:20 UTC  CROP  P13 P13_c02.jpg scan_box=1408,1706,1663,1808 size=700x280
2026-12-03 16:08:20 UTC  CROP  P14 P14_c01.jpg scan_box=391,1940,551,2022 size=700x359
2026-12-03 16:08:20 UTC  CROP  P15 P15_c01.jpg scan_box=293,2050,382,2118 size=700x535
2026-12-03 16:08:21 UTC  CROP  P19 P19_c01.jpg scan_box=1501,2057,1575,2130 size=700x691
2026-12-03 16:11:05 UTC  READINGS  places=11 letters=11 seen_sha256=5aa78d6ffd19f73e5dcbe3e13a70d7a79dab45c0812899070b6ba0e15fc54026
2026-12-03 16:12:52 UTC  CROP  P02 P02_c02.jpg scan_box=640,196,775,272 size=700x394 on=G01
2026-12-03 16:14:03 UTC  APPLY  places=11 changed=9 page_sha256=f032329c075f2174280921c2e2c449cedf8b42f02ee3516456c37dd816b713f6 answers_sha256=a4c4b85946fc64534b97bfe5edb6e50e3bae579b203aeb6f08d9de8cce834d8c unknown_commands=0
2026-12-03 16:14:03 UTC  DONE  all conditions hold
```
