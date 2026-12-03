# How the run worked: Q156x8_12_156-8_062

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_12_156-8_062

Page: cote 156-8, scan 62. Written by tools/done.py from out/progress.log, 2026-12-03 14:49:04 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 8 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 14 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 7 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:14:58 UTC  PLACES  places=18 pictures=6 his=0 placed_by_map=28
2026-12-03 14:16:11 UTC  CROP  P02 P02_c01.jpg scan_box=760,135,840,211 size=700x665
2026-12-03 14:16:11 UTC  CROP  P04 P04_c01.jpg scan_box=266,233,770,339 size=700x147
2026-12-03 14:16:12 UTC  CROP  P05 P05_c01.jpg scan_box=756,354,892,413 size=700x304
2026-12-03 14:16:12 UTC  CROP  P06 P06_c01.jpg scan_box=1139,408,1660,489 size=700x109
2026-12-03 14:16:12 UTC  CROP  P06 P06_c02.jpg scan_box=502,517,789,608 size=700x222
2026-12-03 14:16:12 UTC  CROP  P08 P08_c01.jpg scan_box=1314,596,1579,680 size=700x222
2026-12-03 14:16:12 UTC  CROP  P09 P09_c01.jpg scan_box=755,839,820,908 size=659x700
2026-12-03 14:16:12 UTC  CROP  P10 P10_c01.jpg scan_box=938,826,1163,891 size=700x202
2026-12-03 14:16:12 UTC  CROP  P11 P11_c01.jpg scan_box=899,914,996,977 size=700x455
2026-12-03 14:16:13 UTC  CROP  P13 P13_c01.jpg scan_box=1403,1005,1483,1086 size=691x700
2026-12-03 14:16:13 UTC  CROP  P14 P14_c01.jpg scan_box=357,1268,744,1399 size=700x237
2026-12-03 14:16:13 UTC  CROP  P17 P17_c01.jpg scan_box=1392,1226,1495,1305 size=700x537
2026-12-03 14:16:13 UTC  CROP  P20 P20_c01.jpg scan_box=370,1647,739,1767 size=700x228
2026-12-03 14:16:13 UTC  CROP  P21 P21_c01.jpg scan_box=971,1657,1144,1715 size=700x235
2026-12-03 14:16:13 UTC  CROP  P23 P23_c01.jpg scan_box=1231,1707,1404,1789 size=700x332
2026-12-03 14:16:14 UTC  CROP  P24 P24_c01.jpg scan_box=1052,1891,1150,1994 size=666x700
2026-12-03 14:16:14 UTC  CROP  P26 P26_c01.jpg scan_box=1454,1967,1616,2043 size=700x328
2026-12-03 14:16:14 UTC  CROP  P28 P28_c01.jpg scan_box=1215,2070,1519,2137 size=700x154
2026-12-03 14:17:01 UTC  CROP  P06 P06_c03.jpg scan_box=1429,406,1488,472 size=626x700
2026-12-03 14:17:50 UTC  READINGS  places=18 letters=33 seen_sha256=c68b4428c48170e7cb125caad5f8d8d17a47c159a12fb1eeb48bfb27c7a21470
2026-12-03 14:24:27 UTC  CROP  X01 X01_c01.jpg scan_box=484,1177,715,1269 size=700x279 on=G03
2026-12-03 14:24:27 UTC  CROP  X02 X02_c01.jpg scan_box=726,1750,934,1829 size=700x266 on=G05
2026-12-03 14:29:05 UTC  APPLY  places=18 changed=13 page_sha256=f891bfe1150b8c56136ef029338f331f0e206a1f476f9a091b2c2516f9b7e0d9 answers_sha256=92697b96423aa4d3e7e0789f2832646df6fdc873fa4f5ebd65820b6e5081aa32 unknown_commands=4
2026-12-03 14:29:05 UTC  DONE-NOT-YET  1 missing
2026-12-03 14:29:23 UTC  CROP  X03 X03_c01.jpg scan_box=1263,1208,1386,1319 size=700x632 on=G03
2026-12-03 14:29:24 UTC  APPLY  places=18 changed=13 page_sha256=f891bfe1150b8c56136ef029338f331f0e206a1f476f9a091b2c2516f9b7e0d9 answers_sha256=92697b96423aa4d3e7e0789f2832646df6fdc873fa4f5ebd65820b6e5081aa32 unknown_commands=4
2026-12-03 14:29:24 UTC  DONE  all conditions hold
2026-12-03 14:49:04 UTC  DONE  all conditions hold
```
