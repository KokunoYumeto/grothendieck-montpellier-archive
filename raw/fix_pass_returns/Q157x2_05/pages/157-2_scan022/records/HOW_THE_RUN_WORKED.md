# How the run worked: Q157x2_05_157-2_022

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_05_157-2_022

Page: cote 157-2, scan 22. Written by tools/done.py from out/progress.log, 2026-12-03 18:38:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 9 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 9 |
| low | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:34:27 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=32
2026-12-03 18:35:05 UTC  CROP  P01 P01_c01.jpg scan_box=1031,289,1333,374 size=700x197
2026-12-03 18:35:06 UTC  CROP  P02 P02_c01.jpg scan_box=1336,290,1667,379 size=700x188
2026-12-03 18:35:06 UTC  CROP  P03 P03_c01.jpg scan_box=392,461,515,574 size=700x643
2026-12-03 18:35:06 UTC  CROP  P05 P05_c01.jpg scan_box=596,756,843,825 size=700x196
2026-12-03 18:35:06 UTC  CROP  P07 P07_c01.jpg scan_box=386,942,468,1015 size=700x623
2026-12-03 18:35:06 UTC  CROP  P12 P12_c01.jpg scan_box=1476,1017,1590,1091 size=700x454
2026-12-03 18:35:07 UTC  CROP  P15 P15_c01.jpg scan_box=727,1103,929,1192 size=700x308
2026-12-03 18:35:07 UTC  CROP  P18 P18_c01.jpg scan_box=921,1198,1137,1258 size=700x194
2026-12-03 18:35:07 UTC  CROP  P19 P19_c01.jpg scan_box=1044,1347,1156,1428 size=700x506
2026-12-03 18:35:07 UTC  CROP  P28 P28_c01.jpg scan_box=487,1907,585,2001 size=700x671
2026-12-03 18:35:07 UTC  CROP  P30 P30_c01.jpg scan_box=443,2158,589,2244 size=700x412
2026-12-03 18:35:08 UTC  CROP  P32 P32_c01.jpg scan_box=638,2263,989,2347 size=700x168
2026-12-03 18:36:08 UTC  READINGS  places=12 letters=12 seen_sha256=0fa355a64417bce3596b4007ad36f22d31dde87c24fbe06638e7987944fb399f
2026-12-03 18:36:49 UTC  CROP  P32 P32_c02.jpg scan_box=217,2262,430,2346 size=700x276
2026-12-03 18:36:49 UTC  CROP  X01 X01_c01.jpg scan_box=435,2009,1336,2116 size=700x83 on=G04
2026-12-03 18:37:27 UTC  CROP  X01 X01_c02.jpg scan_box=1118,2014,1342,2079 size=700x203 on=G04
2026-12-03 18:38:13 UTC  APPLY  places=12 changed=9 page_sha256=9604cc12ac20f4bb4a52fe5f514306cba3d843d9b9dbcc1643bb6981a17c1042 answers_sha256=8f9bf1aa94b303193f9e4a11a6b990f82168a14270dc7d021c3f8a9d50bce90b unknown_commands=0
2026-12-03 18:38:14 UTC  DONE  all conditions hold
```
