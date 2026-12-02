# How the run worked: Q85_17_85_097

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q85_17_85_097

Page: cote 85, scan 97. Written by tools/done.py from out/progress.log, 2026-12-02 13:14:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 2 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 3 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

2 places listed.

| by choice | places |
|---|---|
| a letter | 2 |

| decided by | places |
|---|---|
| PLAIN | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:58:27 UTC  PLACES  places=2 pictures=1 his=0 placed_by_map=0
2026-12-02 12:59:20 UTC  CROP  P01 P01_c01.jpg scan_box=235,291,558,818 size=429x700 on=page.jpg
2026-12-02 12:59:21 UTC  CROP  P01 P01_c02.jpg scan_box=900,1532,1483,1991 size=700x551 on=page.jpg
2026-12-02 12:59:21 UTC  CROP  P02 P02_c01.jpg scan_box=904,1815,1483,2334 size=700x627 on=page.jpg
2026-12-02 12:59:43 UTC  READINGS  places=2 letters=4 seen_sha256=3841b5bf6c5efb482fc4e9c536ab0298f02b4ce0e445941cd00438ee780381b3
2026-12-02 13:00:18 UTC  APPLY  places=2 changed=0 page_sha256=409e10265dcd8c4e43367bf2a566b00f421795ee203bb247860bf954ee4582d4 answers_sha256=04a2b293f5902d8732c24be8fe7206eef5282c7d033f0278a903fda4b5eb517d unknown_commands=0
2026-12-02 13:00:19 UTC  DONE  all conditions hold
2026-12-02 13:14:54 UTC  DONE  all conditions hold
```
