# How the run worked: Q157x5_58_157-5_294

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_58_157-5_294

Page: cote 157-5, scan 294. Written by tools/done.py from out/progress.log, 2026-12-03 16:01:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:44:01 UTC  PLACES  places=7 pictures=5 his=0 placed_by_map=13
2026-12-03 15:45:31 UTC  CROP  P03 P03_c01.jpg scan_box=744,598,825,694 size=591x700
2026-12-03 15:45:31 UTC  CROP  P04 P04_c01.jpg scan_box=1387,593,1540,695 size=700x467
2026-12-03 15:45:32 UTC  CROP  P06 P06_c01.jpg scan_box=462,785,534,906 size=417x700
2026-12-03 15:45:32 UTC  CROP  P07 P07_c01.jpg scan_box=1113,741,1212,847 size=654x700
2026-12-03 15:45:32 UTC  CROP  P07 P07_c02.jpg scan_box=1126,814,1256,865 size=700x275
2026-12-03 15:45:33 UTC  CROP  P09 P09_c01.jpg scan_box=1481,1212,1563,1284 size=700x615
2026-12-03 15:45:33 UTC  CROP  P12 P12_c01.jpg scan_box=944,2082,1208,2178 size=700x255
2026-12-03 15:45:33 UTC  CROP  P12 P12_c02.jpg scan_box=1176,2075,1398,2175 size=700x315
2026-12-03 15:45:33 UTC  CROP  P13 P13_c01.jpg scan_box=1022,2224,1137,2301 size=700x469
2026-12-03 15:46:58 UTC  READINGS  places=7 letters=7 seen_sha256=880e5c073e44eb3bde41223d4947b82583de5ac95e86b22d797bef6025d9e2e2
2026-12-03 15:51:54 UTC  APPLY-STOPPED  row P12: decided_by is '}12.\unsure{8|2}.1)}'; write one of STROKE, HIS, PAGE, INK, SKELETON, SENSE, PLAIN (PAGE with its band, e.g. PAGE B03).
2026-12-03 15:52:18 UTC  APPLY  places=7 changed=6 page_sha256=63a7e9b93e3a657fe7cef5f87b3bd24b418c762f70a36b1b604a792b536e2008 answers_sha256=443b707435885621bcf5620a400e0393e35cd96114a63865b7f2397135cb2530 unknown_commands=0
2026-12-03 15:52:18 UTC  DONE  all conditions hold
2026-12-03 15:53:46 UTC  DONE  all conditions hold
2026-12-03 16:01:54 UTC  DONE  all conditions hold
```
