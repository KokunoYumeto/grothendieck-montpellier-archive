# How the run worked: Q157x2_13_157-2_066

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_13_157-2_066

Page: cote 157-2, scan 66. Written by tools/done.py from out/progress.log, 2026-12-03 18:42:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:26:26 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=15
2026-12-03 18:27:40 UTC  CROP  P01 P01_c01.jpg scan_box=334,104,649,195 size=700x202
2026-12-03 18:27:41 UTC  CROP  P03 P03_c01.jpg scan_box=1192,75,1650,184 size=700x167
2026-12-03 18:27:41 UTC  CROP  P04 P04_c01.jpg scan_box=634,186,1129,283 size=700x137
2026-12-03 18:27:42 UTC  CROP  P06 P06_c01.jpg scan_box=885,367,1143,436 size=700x187
2026-12-03 18:27:42 UTC  CROP  P07 P07_c01.jpg scan_box=1466,447,1619,550 size=700x471
2026-12-03 18:27:42 UTC  CROP  P08 P08_c01.jpg scan_box=1083,670,1437,770 size=700x198
2026-12-03 18:27:43 UTC  CROP  P10 P10_c01.jpg scan_box=1140,764,1307,832 size=700x285
2026-12-03 18:27:43 UTC  CROP  P12 P12_c01.jpg scan_box=546,1066,778,1169 size=700x311
2026-12-03 18:27:44 UTC  CROP  P14 P14_c01.jpg scan_box=173,1508,726,1692 size=700x233
2026-12-03 18:27:44 UTC  CROP  P14 P14_c02.jpg scan_box=658,1504,1229,1683 size=700x219
2026-12-03 18:27:45 UTC  CROP  P15 P15_c01.jpg scan_box=283,2279,663,2344 size=700x120
2026-12-03 18:27:45 UTC  CROP  P15 P15_c02.jpg scan_box=682,2274,1068,2344 size=700x127
2026-12-03 18:27:45 UTC  CROP  X01 X01_c01.jpg scan_box=1486,975,1558,1064 size=566x700 on=G03
2026-12-03 18:29:05 UTC  CROP  P14 P14_c03.jpg scan_box=1251,1836,1407,1900 size=700x287 on=G05
2026-12-03 18:30:01 UTC  READINGS  places=10 letters=10 seen_sha256=b0cb1a31137f941961bb73321658e921e9770fa2cc5e22bc0ab3fe3af55d09c5
2026-12-03 18:33:32 UTC  APPLY  places=10 changed=11 page_sha256=3114e3f89aef1b85f7c02bb11e0ba1cb16d680923d4113ccf747ca3198ffa8d4 answers_sha256=f1be5c5bffee8b286f45e9b60d085b11ba50f1d562954c16720b58b8ccba95b3 unknown_commands=0
2026-12-03 18:33:32 UTC  DONE-NOT-YET  1 missing
2026-12-03 18:33:39 UTC  CROP  X02 X02_c01.jpg scan_box=738,941,1125,1034 size=700x168 on=G03
2026-12-03 18:33:48 UTC  APPLY  places=10 changed=11 page_sha256=3114e3f89aef1b85f7c02bb11e0ba1cb16d680923d4113ccf747ca3198ffa8d4 answers_sha256=f1be5c5bffee8b286f45e9b60d085b11ba50f1d562954c16720b58b8ccba95b3 unknown_commands=0
2026-12-03 18:33:49 UTC  DONE  all conditions hold
2026-12-03 18:42:10 UTC  APPLY  places=10 changed=11 page_sha256=3114e3f89aef1b85f7c02bb11e0ba1cb16d680923d4113ccf747ca3198ffa8d4 answers_sha256=a4ce0a151145f8f8d64b4d029317a4b8e33b58a2d535d17589f0ec6ce1b2ae6c unknown_commands=0
2026-12-03 18:42:10 UTC  DONE  all conditions hold
2026-12-03 18:42:54 UTC  DONE  all conditions hold
```
