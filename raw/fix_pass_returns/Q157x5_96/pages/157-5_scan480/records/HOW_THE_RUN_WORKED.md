# How the run worked: Q157x5_96_157-5_480

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_96_157-5_480

Page: cote 157-5, scan 480. Written by tools/done.py from out/progress.log, 2026-12-03 17:02:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 2 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:57:48 UTC  PLACES  places=7 pictures=5 his=0 placed_by_map=20
2026-12-03 16:58:54 UTC  CROP  P02 P02_c01.jpg scan_box=1033,177,1153,253 size=700x443
2026-12-03 16:58:55 UTC  CROP  P05 P05_c01.jpg scan_box=1130,346,1216,421 size=700x610
2026-12-03 16:58:56 UTC  CROP  P06 P06_c01.jpg scan_box=547,444,856,540 size=700x217
2026-12-03 16:58:56 UTC  CROP  P06 P06_c02.jpg scan_box=1242,411,1649,611 size=700x344
2026-12-03 16:58:57 UTC  CROP  P07 P07_c01.jpg scan_box=645,530,788,613 size=700x406
2026-12-03 16:58:57 UTC  CROP  P13 P13_c01.jpg scan_box=256,1364,881,1518 size=700x172
2026-12-03 16:58:58 UTC  CROP  P14 P14_c01.jpg scan_box=1064,1349,1218,1446 size=700x441
2026-12-03 16:58:58 UTC  CROP  P14 P14_c02.jpg scan_box=1226,1328,1426,1493 size=700x578
2026-12-03 16:58:59 UTC  CROP  P19 P19_c01.jpg scan_box=705,1809,901,1912 size=700x368
2026-12-03 16:59:43 UTC  READINGS  places=7 letters=7 seen_sha256=b0c25a1dd70a606b1a905597af95e5a172540ae4fd9a9f660da1d04def4021bc
2026-12-03 17:00:56 UTC  CROP  P20 P20_c01.jpg scan_box=1278,2101,1496,2249 size=700x475
2026-12-03 17:02:21 UTC  APPLY  places=7 changed=4 page_sha256=f9527e164cff497cb1f3d365d36d7cba2e5973840ecfa1389771407b87adf6a2 answers_sha256=ada75f8da3a239479e2bb8df239dc7624f8df8d9912152abf1eea6c8fd12abd2 unknown_commands=0
2026-12-03 17:02:21 UTC  DONE  all conditions hold
```
