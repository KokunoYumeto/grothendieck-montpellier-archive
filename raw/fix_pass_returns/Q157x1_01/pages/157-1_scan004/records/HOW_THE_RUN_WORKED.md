# How the run worked: Q157x1_01_157-1_004

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_01_157-1_004

Page: cote 157-1, scan 4. Written by tools/done.py from out/progress.log, 2026-12-03 15:55:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| low | 4 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:46:35 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=27
2026-12-03 15:47:32 UTC  CROP  P01 P01_c01.jpg scan_box=886,119,1272,195 size=700x138
2026-12-03 15:47:32 UTC  CROP  P02 P02_c01.jpg scan_box=1072,321,1328,394 size=700x200
2026-12-03 15:47:32 UTC  CROP  P04 P04_c01.jpg scan_box=207,596,315,682 size=700x557
2026-12-03 15:47:32 UTC  CROP  P06 P06_c01.jpg scan_box=1187,859,1298,949 size=700x568
2026-12-03 15:47:33 UTC  CROP  P11 P11_c01.jpg scan_box=1298,1164,1434,1240 size=700x391
2026-12-03 15:47:33 UTC  CROP  P12 P12_c01.jpg scan_box=1317,1221,1533,1306 size=700x275
2026-12-03 15:47:33 UTC  CROP  P13 P13_c01.jpg scan_box=781,1360,957,1510 size=700x597
2026-12-03 15:47:33 UTC  CROP  P17 P17_c01.jpg scan_box=1142,1567,1319,1645 size=700x308
2026-12-03 15:47:34 UTC  CROP  P19 P19_c01.jpg scan_box=763,1601,1079,1681 size=700x177
2026-12-03 15:47:34 UTC  CROP  P24 P24_c01.jpg scan_box=657,2159,978,2227 size=700x148
2026-12-03 15:47:34 UTC  CROP  P24 P24_c02.jpg scan_box=989,2144,1482,2211 size=700x95
2026-12-03 15:47:34 UTC  CROP  P25 P25_c01.jpg scan_box=1332,2180,1517,2238 size=700x219
2026-12-03 15:47:34 UTC  CROP  P26 P26_c01.jpg scan_box=298,2275,489,2345 size=700x257
2026-12-03 15:47:35 UTC  CROP  P27 P27_c01.jpg scan_box=1270,2242,1606,2313 size=700x148
2026-12-03 15:47:35 UTC  CROP  P28 P28_c01.jpg scan_box=16,1281,150,1404 size=700x643 on=G03
2026-12-03 15:48:54 UTC  CROP  P14 P14_c01.jpg scan_box=1325,1356,1411,1459 size=584x700
2026-12-03 15:48:55 UTC  CROP  P16 P16_c01.jpg scan_box=247,1572,653,1671 size=700x171
2026-12-03 15:49:23 UTC  READINGS  places=14 letters=14 seen_sha256=dd0c40f36cbb3f796a2a3bf3e74d1b8ad4c73593d0190036114b660a5d50eeb8
2026-12-03 15:53:32 UTC  CROP  X01 X01_c01.jpg scan_box=546,23,854,108 size=700x193 on=page.jpg
2026-12-03 15:53:32 UTC  CROP  X02 X02_c01.jpg scan_box=495,1242,715,1316 size=700x235 on=G03
2026-12-03 15:55:03 UTC  APPLY  places=14 changed=13 page_sha256=be1c88611faec8b4ee18ea2ad2f8c126f9963e5536f8dfb7bef400cb922e1f03 answers_sha256=2f52c7740876180c851ea94507687116891d06eb403e9c2a7a75b4a798f09e74 unknown_commands=0
2026-12-03 15:55:03 UTC  DONE  all conditions hold
```
