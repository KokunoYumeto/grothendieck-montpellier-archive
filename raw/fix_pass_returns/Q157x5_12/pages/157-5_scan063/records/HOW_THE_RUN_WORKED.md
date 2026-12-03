# How the run worked: Q157x5_12_157-5_063

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_12_157-5_063

Page: cote 157-5, scan 63. Written by tools/done.py from out/progress.log, 2026-12-03 16:32:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:01:49 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=15
2026-12-03 16:02:41 UTC  CROP  P01 P01_c01.jpg scan_box=982,111,1522,248 size=700x178
2026-12-03 16:02:41 UTC  CROP  P02 P02_c01.jpg scan_box=1275,235,1665,330 size=700x171
2026-12-03 16:02:42 UTC  CROP  P04 P04_c01.jpg scan_box=1321,435,1454,516 size=700x426
2026-12-03 16:02:42 UTC  CROP  P05 P05_c01.jpg scan_box=249,628,513,755 size=700x337
2026-12-03 16:02:42 UTC  CROP  P07 P07_c01.jpg scan_box=589,933,804,1046 size=700x368
2026-12-03 16:02:42 UTC  CROP  P08 P08_c01.jpg scan_box=976,1290,1336,1384 size=700x183
2026-12-03 16:02:42 UTC  CROP  P13 P13_c01.jpg scan_box=281,1994,557,2140 size=700x370 on=G04
2026-12-03 16:02:43 UTC  CROP  P15 P15_c01.jpg scan_box=838,2210,1006,2343 size=700x554
2026-12-03 16:02:43 UTC  CROP  P15 P15_c02.jpg scan_box=273,2248,451,2325 size=700x303
2026-12-03 16:04:01 UTC  CROP  P01 P01_c02.jpg scan_box=1209,125,1340,188 size=700x337
2026-12-03 16:04:01 UTC  CROP  P05 P05_c02.jpg scan_box=338,641,414,712 size=700x654
2026-12-03 16:04:54 UTC  READINGS  places=8 letters=8 seen_sha256=478be6f0cf942319766dcf357ff296998fe0633efd5805be10f8b6a5cfe0f6c4
2026-12-03 16:06:49 UTC  APPLY  places=8 changed=7 page_sha256=274af2aa161d2f953b227eff53e7226a3b2c909ea9c64b58355e8ecb85bfdc42 answers_sha256=68ab33d92faf3a541f851263a18ad57f0f9295bc8f2e58d6d91dd93a12a612d4 unknown_commands=0
2026-12-03 16:06:49 UTC  DONE  all conditions hold
2026-12-03 16:32:27 UTC  DONE  all conditions hold
```
