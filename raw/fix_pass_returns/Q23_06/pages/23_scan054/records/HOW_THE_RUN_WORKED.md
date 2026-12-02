# How the run worked: Q23_06_23_054

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q23_06_23_054

Page: cote 23, scan 54. Written by tools/done.py from out/progress.log, 2026-12-02 19:42:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 1 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PLAIN | 1 |
| SENSE | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:36:18 UTC  PLACES  places=8 pictures=7 his=0 placed_by_map=16
2026-12-02 19:36:48 UTC  CROP  P01 P01_c01.jpg scan_box=1394,261,1492,336 size=700x536
2026-12-02 19:36:48 UTC  CROP  P04 P04_c01.jpg scan_box=315,608,380,672 size=700x689
2026-12-02 19:36:49 UTC  CROP  P07 P07_c01.jpg scan_box=1158,765,1243,815 size=700x412
2026-12-02 19:36:51 UTC  CROP  P09 P09_c01.jpg scan_box=1367,973,1586,1033 size=700x192
2026-12-02 19:36:51 UTC  CROP  P12 P12_c01.jpg scan_box=1365,1392,1451,1461 size=700x562
2026-12-02 19:36:53 UTC  CROP  P14 P14_c01.jpg scan_box=887,1677,977,1741 size=700x498
2026-12-02 19:36:54 UTC  CROP  P15 P15_c01.jpg scan_box=1300,1821,1402,1883 size=700x425
2026-12-02 19:36:56 UTC  CROP  P16 P16_c01.jpg scan_box=751,1961,920,2024 size=700x261
2026-12-02 19:38:16 UTC  READINGS  places=8 letters=15 seen_sha256=c909ff72b47417d91e1a1c41c04cf50bf8f39466eae0de8170b3c941a988d35c
2026-12-02 19:40:47 UTC  CROP  P13 P13_c01.jpg scan_box=490,1667,688,1742 size=700x265 on=G05
2026-12-02 19:40:47 UTC  CROP  X01 X01_c01.jpg scan_box=1069,624,1342,680 size=700x144 on=G02
2026-12-02 19:41:45 UTC  APPLY  places=8 changed=2 page_sha256=888bfe45ee88375107bcd67a51a87365519ace509badd94ef6bb92dd931b177c answers_sha256=50540a49b532845fbbee045a625675f436f468e14a2b9c39c4dde322280d1d89 unknown_commands=0
2026-12-02 19:41:46 UTC  DONE  all conditions hold
2026-12-02 19:42:15 UTC  DONE  all conditions hold
```
