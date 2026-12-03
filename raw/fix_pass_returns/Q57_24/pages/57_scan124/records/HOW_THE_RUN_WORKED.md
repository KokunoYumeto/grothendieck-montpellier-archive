# How the run worked: Q57_24_57_124

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_24_57_124

Page: cote 57, scan 124. Written by tools/done.py from out/progress.log, 2026-12-03 14:15:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 6 |
| SENSE | 1 |
| SKELETON | 8 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 17 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 9 |
| kept, without a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:09:19 UTC  PLACES  places=23 pictures=4 his=0 placed_by_map=35
2026-12-03 14:10:08 UTC  CROP  P01 P01_c01.jpg scan_box=544,190,910,297 size=700x205
2026-12-03 14:10:08 UTC  CROP  P01 P01_c02.jpg scan_box=967,192,1197,288 size=700x292
2026-12-03 14:10:08 UTC  CROP  P02 P02_c01.jpg scan_box=765,293,1108,382 size=700x182
2026-12-03 14:10:08 UTC  CROP  P03 P03_c01.jpg scan_box=355,348,878,419 size=700x95
2026-12-03 14:10:09 UTC  CROP  P07 P07_c01.jpg scan_box=1362,498,1736,599 size=700x189 on=G02
2026-12-03 14:10:09 UTC  CROP  P10 P10_c01.jpg scan_box=402,854,1030,923 size=700x77
2026-12-03 14:10:09 UTC  CROP  P15 P15_c01.jpg scan_box=1009,1139,1215,1240 size=700x343
2026-12-03 14:10:09 UTC  CROP  P18 P18_c01.jpg scan_box=1109,1176,1737,1348 size=700x192
2026-12-03 14:10:09 UTC  CROP  P19 P19_c01.jpg scan_box=1188,1274,1714,1382 size=700x144
2026-12-03 14:10:09 UTC  CROP  P20 P20_c01.jpg scan_box=396,1494,626,1570 size=700x231
2026-12-03 14:10:10 UTC  CROP  P23 P23_c01.jpg scan_box=398,1588,631,1658 size=700x210 on=G04
2026-12-03 14:10:10 UTC  CROP  P26 P26_c01.jpg scan_box=426,1686,653,1749 size=700x194
2026-12-03 14:10:10 UTC  CROP  P27 P27_c01.jpg scan_box=682,1652,955,1750 size=700x251
2026-12-03 14:10:10 UTC  CROP  P28 P28_c01.jpg scan_box=1474,1683,1623,1754 size=700x334
2026-12-03 14:10:11 UTC  CROP  P29 P29_c01.jpg scan_box=787,1777,1013,1866 size=700x276
2026-12-03 14:10:11 UTC  CROP  P32 P32_c01.jpg scan_box=812,1988,1258,2068 size=700x126
2026-12-03 14:10:11 UTC  CROP  P35 P35_c01.jpg scan_box=868,2086,1183,2180 size=700x209
2026-12-03 14:10:11 UTC  CROP  P35 P35_c02.jpg scan_box=1178,2084,1627,2189 size=700x164
2026-12-03 14:10:59 UTC  CROP  P18 P18_c02.jpg scan_box=1378,1176,1736,1280 size=700x203
2026-12-03 14:10:59 UTC  CROP  P19 P19_c02.jpg scan_box=391,1388,523,1477 size=700x472
2026-12-03 14:10:59 UTC  CROP  P23 P23_c02.jpg scan_box=1384,1494,1630,1560 size=700x188
2026-12-03 14:11:00 UTC  CROP  P28 P28_c02.jpg scan_box=418,1771,775,1857 size=700x169
2026-12-03 14:11:00 UTC  CROP  P11 P11_c01.jpg scan_box=397,948,490,1045 size=671x700
2026-12-03 14:11:00 UTC  CROP  P34 P34_c01.jpg scan_box=487,2096,768,2171 size=700x187
2026-12-03 14:11:44 UTC  READINGS  places=23 letters=46 seen_sha256=c229cb41b6af4772fa09e57bbbdbc6f01ac71bea0d3321ddf065e3c3a8e9094f
2026-12-03 14:12:32 UTC  CROP  P18 P18_c03.jpg scan_box=1187,1255,1724,1341 size=700x112
2026-12-03 14:12:32 UTC  CROP  X02 X02_c01.jpg scan_box=430,1879,764,2070 size=700x400 on=G04
2026-12-03 14:15:09 UTC  APPLY  places=23 changed=10 page_sha256=8b0e89e966762e427bfb420574cbf5604ada80c41aa57475ee4c5cabe24e3817 answers_sha256=265518ff7517477a76de6d625e993a99ebc3967f88a7edc16ae5bbfeb549721b unknown_commands=0
2026-12-03 14:15:10 UTC  DONE  all conditions hold
```
