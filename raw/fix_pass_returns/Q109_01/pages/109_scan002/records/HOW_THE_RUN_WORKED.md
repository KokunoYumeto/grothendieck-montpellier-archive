# How the run worked: Q109_01_109_002

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q109_01_109_002

Page: cote 109, scan 2. Written by tools/done.py from out/progress.log, 2026-12-02 19:30:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 2 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 4 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

2 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| open | 1 |

| decided by | places |
|---|---|
| PLAIN | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:26:20 UTC  PLACES  places=2 pictures=1 his=0 placed_by_map=2
2026-12-02 19:27:01 UTC  CROP  P01 P01_c01.jpg scan_box=87,108,277,244 size=700x501
2026-12-02 19:27:01 UTC  CROP  P01 P01_c02.jpg scan_box=246,241,678,370 size=700x209
2026-12-02 19:27:02 UTC  CROP  P01 P01_c03.jpg scan_box=21,785,277,906 size=700x331
2026-12-02 19:27:02 UTC  CROP  P02 P02_c01.jpg scan_box=302,996,425,1102 size=700x603
2026-12-02 19:28:33 UTC  READINGS  places=2 letters=4 seen_sha256=f861ea53f5e871a52df160b14f3844dfbac0a1c537f69755e02a8f4de1ade1e8
2026-12-02 19:30:16 UTC  APPLY  places=2 changed=1 page_sha256=e8d0b08b9e9658d037ca776c0ea251041d1e9162e8f12e670a655f10e2ad0238 answers_sha256=731042a2f7584eb4d13f0257d88ed8dbd164e72b248ca0b6e6f335baed69c0eb unknown_commands=0
2026-12-02 19:30:17 UTC  DONE  all conditions hold
```
