# How the run worked: Q93_11_93_198

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_11_93_198

Page: cote 93, scan 198. Written by tools/done.py from out/progress.log, 2026-12-02 19:30:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 3 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 4 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

3 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:27:21 UTC  PLACES  places=3 pictures=1 his=0 placed_by_map=4
2026-12-02 19:27:48 UTC  CROP  P02 P02_c01.jpg scan_box=556,292,780,376 size=700x262
2026-12-02 19:27:49 UTC  CROP  P03 P03_c01.jpg scan_box=1113,306,1292,366 size=700x235
2026-12-02 19:27:49 UTC  CROP  P04 P04_c01.jpg scan_box=1062,451,1315,552 size=700x279
2026-12-02 19:28:10 UTC  CROP  P03 P03_c02.jpg scan_box=1296,302,1369,359 size=700x547
2026-12-02 19:28:46 UTC  READINGS  places=3 letters=6 seen_sha256=c26d3244cec4ca81f64b0cb37b060724b97027bae89d1745ec4154b8471c0a12
2026-12-02 19:29:06 UTC  CROP  P02 P02_c02.jpg scan_box=598,298,659,340 size=700x482
2026-12-02 19:30:12 UTC  APPLY  places=3 changed=2 page_sha256=1e654aaa2aa5231577d5cbad754379f33512a7c445038958c7d05732c8b3b788 answers_sha256=46b43a46a856793d16698eeba6663f49f2cdf5f790a5b2f89710bb8224c82221 unknown_commands=0
2026-12-02 19:30:13 UTC  DONE  all conditions hold
```
