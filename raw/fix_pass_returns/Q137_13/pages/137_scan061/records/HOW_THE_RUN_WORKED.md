# How the run worked: Q137_13_137_061

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q137_13_137_061

Page: cote 137, scan 61. Written by tools/done.py from out/progress.log, 2026-12-03 09:05:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 9 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 4 |
| SKELETON | 4 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 10 |
| low | 4 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 4 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:59:20 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=24
2026-12-03 09:00:07 UTC  CROP  P01 P01_c01.jpg scan_box=1039,101,1335,184 size=700x196
2026-12-03 09:00:07 UTC  CROP  P02 P02_c01.jpg scan_box=342,207,909,252 size=700x56
2026-12-03 09:00:08 UTC  CROP  P04 P04_c01.jpg scan_box=653,235,781,274 size=700x213
2026-12-03 09:00:08 UTC  CROP  P05 P05_c01.jpg scan_box=1128,205,1402,279 size=700x189
2026-12-03 09:00:09 UTC  CROP  P06 P06_c01.jpg scan_box=729,298,972,363 size=700x187
2026-12-03 09:00:09 UTC  CROP  P07 P07_c01.jpg scan_box=577,439,886,498 size=700x134
2026-12-03 09:00:09 UTC  CROP  P08 P08_c01.jpg scan_box=487,593,555,659 size=700x679
2026-12-03 09:00:10 UTC  CROP  P10 P10_c01.jpg scan_box=365,660,541,737 size=700x306
2026-12-03 09:00:10 UTC  CROP  P12 P12_c01.jpg scan_box=872,758,979,813 size=700x360
2026-12-03 09:00:11 UTC  CROP  P13 P13_c01.jpg scan_box=687,868,872,939 size=700x269
2026-12-03 09:00:11 UTC  CROP  P15 P15_c01.jpg scan_box=562,1065,834,1109 size=700x113
2026-12-03 09:00:11 UTC  CROP  P16 P16_c01.jpg scan_box=956,1059,1080,1110 size=700x288
2026-12-03 09:00:12 UTC  CROP  P17 P17_c01.jpg scan_box=1015,1093,1288,1191 size=700x251
2026-12-03 09:00:12 UTC  CROP  P23 P23_c01.jpg scan_box=1422,1602,1485,1676 size=596x700
2026-12-03 09:00:12 UTC  CROP  P24 P24_c01.jpg scan_box=444,1649,622,1722 size=700x287
2026-12-03 09:00:56 UTC  CROP  P18 P18_c01.jpg scan_box=421,1296,854,1367 size=700x115 on=page.jpg
2026-12-03 09:00:56 UTC  CROP  P19 P19_c01.jpg scan_box=772,1300,1423,1367 size=700x72 on=page.jpg
2026-12-03 09:00:57 UTC  CROP  P05 P05_c02.jpg scan_box=1339,197,1403,275 size=574x700
2026-12-03 09:00:57 UTC  CROP  P10 P10_c02.jpg scan_box=379,674,454,740 size=700x616
2026-12-03 09:00:57 UTC  CROP  P17 P17_c02.jpg scan_box=1067,1099,1285,1174 size=700x241
2026-12-03 09:01:53 UTC  READINGS  places=18 letters=33 seen_sha256=0aa973a0b4ffb7dc42617914077e999669f27198ad2844f7c81117b8102f2ea3
2026-12-03 09:03:32 UTC  CROP  X01 X01_c01.jpg scan_box=667,864,780,928 size=700x396 on=G02
2026-12-03 09:05:03 UTC  APPLY  places=18 changed=14 page_sha256=ceccbfc584a0813f3c118fe6d9a5e5f45650ece81d39b7001df5b533d45b257f answers_sha256=6b22b937a6e326cb7f5c8a4c3572ec8765636348cba10a2e82664121559b0546 unknown_commands=0
2026-12-03 09:05:03 UTC  DONE  all conditions hold
```
