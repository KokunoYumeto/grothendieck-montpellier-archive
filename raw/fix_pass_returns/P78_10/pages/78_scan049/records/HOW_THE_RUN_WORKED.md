# How the run worked: P78_10_78_049

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P78_10_78_049

Page: cote 78, scan 49. Written by tools/done.py from out/progress.log, 2026-12-01 18:44:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 18:41:27 UTC  PLACES  places=5 pictures=3 his=0 placed_by_map=7
2026-12-01 18:42:05 UTC  CROP  P02 P02_c01.jpg scan_box=985,48,1281,156 size=700x255
2026-12-01 18:42:07 UTC  CROP  P04 P04_c01.jpg scan_box=250,376,377,468 size=700x507
2026-12-01 18:42:07 UTC  CROP  P05 P05_c01.jpg scan_box=991,563,1282,707 size=700x346
2026-12-01 18:42:08 UTC  CROP  P05 P05_c02.jpg scan_box=1317,583,1633,706 size=700x272
2026-12-01 18:42:08 UTC  CROP  P05 P05_c03.jpg scan_box=1072,702,1451,851 size=700x275
2026-12-01 18:42:09 UTC  CROP  P06 P06_c01.jpg scan_box=737,873,1398,1012 size=700x147
2026-12-01 18:42:15 UTC  CROP  P07 P07_c01.jpg scan_box=262,1016,654,1123 size=700x191
2026-12-01 18:42:55 UTC  READINGS  places=5 letters=10 seen_sha256=4263b3750de2aa6d236011ccaa715fbcf655281f2d5961af1150d1aa8b0f9ff7
2026-12-01 18:44:04 UTC  APPLY  places=5 changed=2 page_sha256=63dbb6195a410280edfad840eecf6377e4b684bad64911b9a1c672141b6a8de4 answers_sha256=68584a3b1e6ce5e60425e15768a65ef13803a50f3e165200160ddd0317d6c5df unknown_commands=0
2026-12-01 18:44:05 UTC  DONE  all conditions hold
```
