# How the run worked: Q157x5_40_157-5_202

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_40_157-5_202

Page: cote 157-5, scan 202. Written by tools/done.py from out/progress.log, 2026-12-03 16:00:13 UTC.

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
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:56:01 UTC  PLACES  places=7 pictures=5 his=0 placed_by_map=26
2026-12-03 15:56:39 UTC  CROP  P04 P04_c01.jpg scan_box=1160,232,1320,337 size=700x459
2026-12-03 15:56:39 UTC  CROP  P15 P15_c01.jpg scan_box=1028,1514,1575,1660 size=700x187
2026-12-03 15:56:39 UTC  CROP  P15 P15_c02.jpg scan_box=237,1715,366,1802 size=700x472
2026-12-03 15:56:40 UTC  CROP  P19 P19_c01.jpg scan_box=1370,1721,1616,1799 size=700x222
2026-12-03 15:56:40 UTC  CROP  P22 P22_c01.jpg scan_box=251,2021,629,2136 size=700x213
2026-12-03 15:56:40 UTC  CROP  P24 P24_c01.jpg scan_box=1470,2165,1584,2236 size=700x436
2026-12-03 15:56:40 UTC  CROP  P25 P25_c01.jpg scan_box=555,2262,877,2343 size=700x176
2026-12-03 15:56:40 UTC  CROP  P27 P27_c01.jpg scan_box=1028,960,1657,1157 size=700x219 on=G03
2026-12-03 15:57:42 UTC  CROP  P27 P27_c02.jpg scan_box=1053,1046,1664,1184 size=700x158 on=G03
2026-12-03 15:58:03 UTC  READINGS  places=7 letters=7 seen_sha256=fc2a34dd6a16c1d06b3d259d1ea398dd007a3abe467d1059dae431527cc519ff
2026-12-03 15:59:38 UTC  CROP  X01 X01_c01.jpg scan_box=1320,1141,1663,1250 size=700x222 on=G03
2026-12-03 16:00:13 UTC  APPLY  places=7 changed=8 page_sha256=33c1241902565e136dadbe28f76ae93638e052f88b9a285f37690c622e388dfb answers_sha256=738deb29451311dcff8ec10367e29d94528112652f99f1db5bfe524553ea3874 unknown_commands=0
2026-12-03 16:00:13 UTC  DONE  all conditions hold
```
