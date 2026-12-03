# How the run worked: Q157x5_68_157-5_340

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_68_157-5_340

Page: cote 157-5, scan 340. Written by tools/done.py from out/progress.log, 2026-12-03 15:33:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 1 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:28:07 UTC  PLACES  places=11 pictures=6 his=0 placed_by_map=13
2026-12-03 15:29:05 UTC  CROP  P02 P02_c01.jpg scan_box=1140,200,1330,274 size=700x273
2026-12-03 15:29:05 UTC  CROP  P03 P03_c01.jpg scan_box=1347,239,1481,328 size=700x465
2026-12-03 15:29:05 UTC  CROP  P04 P04_c01.jpg scan_box=1213,695,1461,831 size=700x384
2026-12-03 15:29:06 UTC  CROP  P04 P04_c02.jpg scan_box=509,572,589,752 size=311x700
2026-12-03 15:29:06 UTC  CROP  P05 P05_c01.jpg scan_box=321,893,524,976 size=700x286
2026-12-03 15:29:06 UTC  CROP  P06 P06_c01.jpg scan_box=649,955,912,1031 size=700x202
2026-12-03 15:29:06 UTC  CROP  P08 P08_c01.jpg scan_box=1185,1036,1370,1108 size=700x272
2026-12-03 15:29:07 UTC  CROP  P09 P09_c01.jpg scan_box=1107,1124,1465,1207 size=700x162
2026-12-03 15:29:07 UTC  CROP  P10 P10_c01.jpg scan_box=314,1401,605,1511 size=700x265
2026-12-03 15:29:07 UTC  CROP  P11 P11_c01.jpg scan_box=640,1396,998,1513 size=700x229
2026-12-03 15:29:07 UTC  CROP  P12 P12_c01.jpg scan_box=340,1719,612,1954 size=700x605
2026-12-03 15:29:07 UTC  CROP  P12 P12_c02.jpg scan_box=886,1932,1318,2081 size=700x241
2026-12-03 15:29:08 UTC  CROP  P13 P13_c01.jpg scan_box=1078,2108,1459,2224 size=700x213
2026-12-03 15:30:47 UTC  READINGS  places=11 letters=11 seen_sha256=d706d15364a3566d4bf85a2d194baadd996909c33aa510ee92ccb75a0cf3547e
2026-12-03 15:31:19 UTC  CROP-REFUSED  P13 used=13 cap=13
2026-12-03 15:33:43 UTC  APPLY  places=11 changed=8 page_sha256=5420cd5e95af3fed8d1254f7df580a06426247201ee8697b204dc03dd29babd9 answers_sha256=a7afe3669fdb9ed23ddeb4998ad47c96f007f9fc82b968ca84893a1b1ee9c987 unknown_commands=0
2026-12-03 15:33:43 UTC  DONE  all conditions hold
```
