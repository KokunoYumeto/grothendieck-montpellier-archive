# How the run worked: Q137_11_137_052

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q137_11_137_052

Page: cote 137, scan 52. Written by tools/done.py from out/progress.log, 2026-12-03 14:24:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 2 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:20:32 UTC  PLACES  places=4 pictures=3 his=0 placed_by_map=4
2026-12-03 14:21:28 UTC  CROP  P01 P01_c01.jpg scan_box=550,58,942,142 size=700x150
2026-12-03 14:21:28 UTC  CROP  P02 P02_c01.jpg scan_box=563,422,1171,524 size=700x117
2026-12-03 14:21:28 UTC  CROP  P02 P02_c02.jpg scan_box=442,1368,1054,1510 size=700x162
2026-12-03 14:21:29 UTC  CROP  P02 P02_c03.jpg scan_box=1040,1602,1511,1729 size=700x189
2026-12-03 14:21:29 UTC  CROP  P03 P03_c01.jpg scan_box=523,2002,731,2184 size=700x612
2026-12-03 14:21:29 UTC  CROP  P03 P03_c02.jpg scan_box=834,1990,1236,2177 size=700x326
2026-12-03 14:21:29 UTC  CROP  P04 P04_c01.jpg scan_box=628,2158,1236,2235 size=700x89
2026-12-03 14:22:20 UTC  READINGS  places=4 letters=8 seen_sha256=a8534235bb2a63c26b3eb12b5e078d0f638513c98c40e834053493befcd0ad8f
2026-12-03 14:24:49 UTC  APPLY  places=4 changed=3 page_sha256=ddd631d6ca61855fe4be8935789b3f253da95f93f9773919d573b8734129f6ff answers_sha256=97ee20e518294fbf3eeb8b728b65c594ef9ace4d233196f26589ec4a620eaec8 unknown_commands=0
2026-12-03 14:24:49 UTC  DONE  all conditions hold
```
