# How the run worked: Q157x4_36_157-4_179

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_36_157-4_179

Page: cote 157-4, scan 179. Written by tools/done.py from out/progress.log, 2026-12-03 15:28:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 7 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:23:51 UTC  PLACES  places=12 pictures=3 his=0 placed_by_map=35
2026-12-03 15:24:50 UTC  CROP  P01 P01_c01.jpg scan_box=796,92,1587,186 size=700x83
2026-12-03 15:24:50 UTC  CROP  P03 P03_c01.jpg scan_box=406,228,524,293 size=700x386
2026-12-03 15:24:50 UTC  CROP  P04 P04_c01.jpg scan_box=734,274,1110,354 size=700x149
2026-12-03 15:24:51 UTC  CROP  P05 P05_c01.jpg scan_box=1236,192,1658,276 size=700x139
2026-12-03 15:24:51 UTC  CROP  P06 P06_c01.jpg scan_box=335,462,451,535 size=700x441
2026-12-03 15:24:52 UTC  CROP  P06 P06_c02.jpg scan_box=1050,366,1494,530 size=700x259
2026-12-03 15:24:52 UTC  CROP  P19 P19_c01.jpg scan_box=1385,1142,1540,1213 size=700x321
2026-12-03 15:24:52 UTC  CROP  P20 P20_c01.jpg scan_box=281,1413,358,1470 size=700x518
2026-12-03 15:24:53 UTC  CROP  P22 P22_c01.jpg scan_box=1394,1202,1508,1297 size=700x583
2026-12-03 15:24:53 UTC  CROP  P28 P28_c01.jpg scan_box=850,1793,1116,1895 size=700x268
2026-12-03 15:24:53 UTC  CROP  P31 P31_c01.jpg scan_box=882,2115,1048,2192 size=700x325
2026-12-03 15:24:54 UTC  CROP  P34 P34_c01.jpg scan_box=1434,2119,1656,2206 size=700x274
2026-12-03 15:24:54 UTC  CROP  P34 P34_c02.jpg scan_box=293,2280,405,2339 size=700x369
2026-12-03 15:24:54 UTC  CROP  P35 P35_c01.jpg scan_box=1025,2220,1430,2321 size=700x175
2026-12-03 15:26:13 UTC  READINGS  places=12 letters=12 seen_sha256=a3d69b36a86b8eb02deae5058a5f8639908c4628e47589cbfaab1822b451eacb
2026-12-03 15:28:43 UTC  APPLY  places=12 changed=10 page_sha256=e22121335b5cf7994bc1df5b5a85d81131d614d9c8f62e9e7f60868d2217d836 answers_sha256=9a17e4765bf7fbd0b65d53bd24935e8109c3a96863131ebde92a157bbf2a0589 unknown_commands=0
2026-12-03 15:28:44 UTC  DONE  all conditions hold
```
