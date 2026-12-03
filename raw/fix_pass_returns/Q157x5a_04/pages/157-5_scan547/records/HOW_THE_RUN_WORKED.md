# How the run worked: Q157x5a_04_157-5_547

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_04_157-5_547

Page: cote 157-5, scan 547. Written by tools/done.py from out/progress.log, 2026-12-03 18:42:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 2 |

| decided by | places |
|---|---|
| PAGE | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:38:36 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=25
2026-12-03 18:39:32 UTC  CROP  P01 P01_c01.jpg scan_box=532,107,588,162 size=700x688
2026-12-03 18:39:32 UTC  CROP  P02 P02_c01.jpg scan_box=1063,74,1282,178 size=700x332
2026-12-03 18:39:33 UTC  CROP  P09 P09_c01.jpg scan_box=1060,622,1186,725 size=700x572
2026-12-03 18:39:33 UTC  CROP  P09 P09_c02.jpg scan_box=1225,608,1464,708 size=700x293
2026-12-03 18:39:33 UTC  CROP  P10 P10_c01.jpg scan_box=406,847,671,994 size=700x388
2026-12-03 18:39:33 UTC  CROP  P11 P11_c01.jpg scan_box=732,851,1002,955 size=700x270
2026-12-03 18:39:33 UTC  CROP  P12 P12_c01.jpg scan_box=1315,801,1461,904 size=700x494
2026-12-03 18:39:33 UTC  CROP  P14 P14_c01.jpg scan_box=743,1021,1159,1171 size=700x252
2026-12-03 18:39:34 UTC  CROP  P16 P16_c01.jpg scan_box=438,1834,704,1921 size=700x229
2026-12-03 18:39:34 UTC  CROP  P22 P22_c01.jpg scan_box=225,2179,586,2277 size=700x190
2026-12-03 18:41:04 UTC  READINGS  places=9 letters=9 seen_sha256=f10e1cc0bdf1fa0bf3a1fd7c6d6f2f18ba0b9ff0ae83a94bf046eeb72a969c6e
2026-12-03 18:41:14 UTC  CROP  P02 P02_c02.jpg scan_box=770,274,873,346 size=700x489 on=G02
2026-12-03 18:41:14 UTC  CROP  X01 X01_c01.jpg scan_box=778,1969,1028,2059 size=700x252 on=G04
2026-12-03 18:42:41 UTC  APPLY  places=9 changed=9 page_sha256=7989cdca101092b6a098d2a9d8bafd2ca2e0993fcb8b74705cf70f97dd26bb18 answers_sha256=c0e62920a9bd1bd8bc1279e0e379b44ce9d06ab27f01195feb92e27e1638c9c2 unknown_commands=0
2026-12-03 18:42:41 UTC  DONE  all conditions hold
```
