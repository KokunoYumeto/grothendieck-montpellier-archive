# How the run worked: Q57_31_57_179

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_31_57_179

Page: cote 57, scan 179. Written by tools/done.py from out/progress.log, 2026-12-03 15:43:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| SKELETON | 5 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:29:04 UTC  PLACES  places=13 pictures=6 his=0 placed_by_map=19
2026-12-03 15:30:05 UTC  CROP  P01 P01_c01.jpg scan_box=1429,70,1566,152 size=700x419
2026-12-03 15:30:05 UTC  CROP  P01 P01_c02.jpg scan_box=286,164,572,264 size=700x245
2026-12-03 15:30:06 UTC  CROP  P03 P03_c01.jpg scan_box=492,386,610,459 size=700x433
2026-12-03 15:30:06 UTC  CROP  P05 P05_c01.jpg scan_box=894,630,1026,696 size=700x350
2026-12-03 15:30:06 UTC  CROP  P07 P07_c01.jpg scan_box=195,801,500,878 size=700x177
2026-12-03 15:30:06 UTC  CROP  P08 P08_c01.jpg scan_box=945,860,1058,923 size=700x390
2026-12-03 15:30:07 UTC  CROP  P09 P09_c01.jpg scan_box=1098,943,1530,1032 size=700x144
2026-12-03 15:30:07 UTC  CROP  P10 P10_c01.jpg scan_box=760,1071,1073,1140 size=700x154
2026-12-03 15:30:07 UTC  CROP  P12 P12_c01.jpg scan_box=1521,1054,1640,1137 size=700x488
2026-12-03 15:30:07 UTC  CROP  P14 P14_c01.jpg scan_box=381,1382,570,1503 size=700x448
2026-12-03 15:30:08 UTC  CROP  P15 P15_c01.jpg scan_box=829,1703,1128,1791 size=700x206
2026-12-03 15:30:08 UTC  CROP  P17 P17_c01.jpg scan_box=1318,1821,1611,1917 size=700x229
2026-12-03 15:30:08 UTC  CROP  P18 P18_c01.jpg scan_box=937,2014,1329,2098 size=700x150
2026-12-03 15:30:08 UTC  CROP  P19 P19_c01.jpg scan_box=989,2083,1618,2126 size=700x48
2026-12-03 15:30:09 UTC  CROP  X01 X01_c01.jpg scan_box=1290,787,1521,851 size=700x194 on=G03
2026-12-03 15:31:55 UTC  READINGS  places=13 letters=26 seen_sha256=c17582c6a488886bf4fa316e433159d3f5fa62a4aba1422dbfc3adba8ef54ae7
2026-12-03 15:35:03 UTC  CROP  X02 X02_c01.jpg scan_box=946,733,1128,807 size=700x285 on=G03
2026-12-03 15:35:04 UTC  CROP  X03 X03_c01.jpg scan_box=378,1610,684,1704 size=700x215 on=G05
2026-12-03 15:36:55 UTC  APPLY  places=13 changed=9 page_sha256=7ef05754ac1cb5216b41cbe24d044ef17a5c549284fbaf7779757e1f7cab5578 answers_sha256=e3077a2e3d120bd3192e2018804a52ed6ddfdff11c2428c58a10ceb21d295713 unknown_commands=0
2026-12-03 15:36:55 UTC  DONE  all conditions hold
2026-12-03 15:43:34 UTC  DONE  all conditions hold
2026-12-03 15:43:48 UTC  DONE  all conditions hold
```
