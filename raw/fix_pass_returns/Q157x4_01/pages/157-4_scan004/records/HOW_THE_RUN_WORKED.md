# How the run worked: Q157x4_01_157-4_004

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_01_157-4_004

Page: cote 157-4, scan 4. Written by tools/done.py from out/progress.log, 2026-12-03 16:02:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 10 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 9 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| changed, without a close-up | 3 |
| kept, on a close-up | 3 |

Changed without a close-up: P01 (none (G01 x1.00)), P09 (none (G02 x0.75)), P10 (none (G02 x0.75)).

## The log

```
2026-12-03 15:55:28 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=27
2026-12-03 15:57:14 UTC  CROP  P03 P03_c01.jpg scan_box=1385,357,1622,443 size=700x254
2026-12-03 15:57:14 UTC  CROP  P05 P05_c01.jpg scan_box=960,546,1172,621 size=700x248
2026-12-03 15:57:15 UTC  CROP  P06 P06_c01.jpg scan_box=415,647,962,759 size=700x143
2026-12-03 15:57:15 UTC  CROP  P12 P12_c01.jpg scan_box=660,977,754,1084 size=615x700
2026-12-03 15:57:15 UTC  CROP  P15 P15_c01.jpg scan_box=245,1311,801,1439 size=700x161
2026-12-03 15:57:15 UTC  CROP  P15 P15_c02.jpg scan_box=769,1267,1325,1398 size=700x165
2026-12-03 15:57:15 UTC  CROP  P15 P15_c03.jpg scan_box=1258,1235,1670,1375 size=700x238
2026-12-03 15:57:16 UTC  CROP  P16 P16_c01.jpg scan_box=1199,1341,1470,1431 size=700x232 on=G03
2026-12-03 15:57:16 UTC  CROP  P18 P18_c01.jpg scan_box=277,1605,514,1686 size=700x239
2026-12-03 15:57:16 UTC  CROP  P20 P20_c01.jpg scan_box=785,1572,886,1647 size=700x520 on=G04
2026-12-03 15:57:16 UTC  CROP  P26 P26_c01.jpg scan_box=272,2243,419,2315 size=700x343
2026-12-03 15:57:16 UTC  CROP  P28 P28_c01.jpg scan_box=9,912,286,1177 size=700x670 on=G03
2026-12-03 15:58:12 UTC  CROP  P15 P15_c04.jpg scan_box=602,1352,939,1424 size=700x150
2026-12-03 15:58:12 UTC  CROP  P29 P29_c01.jpg scan_box=11,1140,291,1622 size=407x700
2026-12-03 15:58:13 UTC  CROP  P30 P30_c01.jpg scan_box=11,1678,323,2145 size=468x700
2026-12-03 15:59:08 UTC  READINGS  places=13 letters=13 seen_sha256=6901f4980794755ae9d6cf43becda04612283e2397881f732c6964801803e233
2026-12-03 16:02:28 UTC  APPLY  places=13 changed=10 page_sha256=695c098fdea04fead6b655523e659e01802102d64fb1bf6988bd272e347d07be answers_sha256=00725d9457bb68894172854d097b968452efca26717e8873f329b40f60a9e9b5 unknown_commands=0
2026-12-03 16:02:29 UTC  DONE  all conditions hold
```
