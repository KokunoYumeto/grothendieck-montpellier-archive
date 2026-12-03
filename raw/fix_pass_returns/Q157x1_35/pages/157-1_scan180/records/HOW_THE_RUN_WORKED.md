# How the run worked: Q157x1_35_157-1_180

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_35_157-1_180

Page: cote 157-1, scan 180. Written by tools/done.py from out/progress.log, 2026-12-03 18:31:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 2 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 3 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

2 places listed.

| by choice | places |
|---|---|
| mine | 1 |
| open | 1 |

| decided by | places |
|---|---|
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:28:41 UTC  PLACES  places=2 pictures=2 his=0 placed_by_map=7
2026-12-03 18:28:59 UTC  CROP  P04 P04_c01.jpg scan_box=814,277,938,350 size=700x412
2026-12-03 18:29:00 UTC  CROP  P07 P07_c01.jpg scan_box=498,810,703,896 size=700x294
2026-12-03 18:29:00 UTC  CROP  P07 P07_c02.jpg scan_box=701,806,830,886 size=700x434
2026-12-03 18:29:30 UTC  READINGS  places=2 letters=2 seen_sha256=b18c211836b776b589ddf405db88a4e62f7a16db014b051429e5d34948be8a0e
2026-12-03 18:30:02 UTC  CROP  X01 X01_c01.jpg scan_box=1360,168,1510,241 size=700x341 on=G01
2026-12-03 18:31:16 UTC  APPLY  places=2 changed=2 page_sha256=927a637e9f6fbe798fc1da02d5029dfbe649ab88aa6009fe36a8e1d3f1bb2ac2 answers_sha256=0030ff27a18de2472151e28fae3dd4a181b097b22a8c8b92f65b1779b80c05e7 unknown_commands=0
2026-12-03 18:31:17 UTC  DONE  all conditions hold
2026-12-03 18:31:34 UTC  DONE  all conditions hold
```
