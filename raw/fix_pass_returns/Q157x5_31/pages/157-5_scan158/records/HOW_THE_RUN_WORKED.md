# How the run worked: Q157x5_31_157-5_158

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_31_157-5_158

Page: cote 157-5, scan 158. Written by tools/done.py from out/progress.log, 2026-12-03 20:18:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 4 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 3 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:15:35 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=19
2026-12-03 20:15:46 UTC  CROP  P02 P02_c01.jpg scan_box=975,156,1144,271 size=700x476
2026-12-03 20:15:46 UTC  CROP  P04 P04_c01.jpg scan_box=695,264,857,378 size=700x493
2026-12-03 20:15:46 UTC  CROP  P07 P07_c01.jpg scan_box=224,721,539,815 size=700x209
2026-12-03 20:15:46 UTC  CROP  P07 P07_c02.jpg scan_box=562,728,924,879 size=700x292
2026-12-03 20:15:46 UTC  CROP  P10 P10_c01.jpg scan_box=590,1007,1141,1181 size=700x221
2026-12-03 20:15:46 UTC  CROP  P10 P10_c02.jpg scan_box=934,1005,1505,1285 size=700x343
2026-12-03 20:15:46 UTC  CROP  P10 P10_c03.jpg scan_box=588,1152,1110,1395 size=700x326
2026-12-03 20:15:46 UTC  CROP  P12 P12_c01.jpg scan_box=545,1609,1026,1736 size=700x185
2026-12-03 20:15:47 UTC  CROP  P17 P17_c01.jpg scan_box=1283,2102,1661,2210 size=700x200
2026-12-03 20:15:47 UTC  CROP  P17 P17_c02.jpg scan_box=366,2268,783,2340 size=700x121
2026-12-03 20:15:47 UTC  CROP  P19 P19_c01.jpg scan_box=1102,2253,1568,2341 size=700x132
2026-12-03 20:15:47 UTC  CROP  P20 P20_c01.jpg scan_box=32,579,472,1066 size=632x700 on=page.jpg
2026-12-03 20:15:47 UTC  CROP  P20 P20_c02.jpg scan_box=76,610,552,859 size=700x366 on=page.jpg
2026-12-03 20:16:04 UTC  READINGS  places=8 letters=8 seen_sha256=42419af4833fa59e188201d51d2407ce4118d1d6b9d7f458f731c9a37b3b7a44
2026-12-03 20:16:10 UTC  CROP  P13 P13_c01.jpg scan_box=937,1758,1438,1876 size=700x165
2026-12-03 20:16:10 UTC  CROP  P14 P14_c01.jpg scan_box=1045,1838,1293,1931 size=700x262
2026-12-03 20:16:10 UTC  CROP  P15 P15_c01.jpg scan_box=1047,1936,1451,2022 size=700x149 on=G04
2026-12-03 20:16:10 UTC  CROP  P16 P16_c01.jpg scan_box=304,2170,761,2283 size=700x173
2026-12-03 20:16:51 UTC  APPLY  places=8 changed=6 page_sha256=83586fa8ba3781de8f3c0b849b120b33805c9098bfeb8eab10eb46461be47892 answers_sha256=7d8f6d0b9b63d3d562876855c4ebfc1acbcaae91dcffac6e41bc11b43b35c038 unknown_commands=0
2026-12-03 20:16:51 UTC  DONE  all conditions hold
2026-12-03 20:18:30 UTC  DONE  all conditions hold
```
