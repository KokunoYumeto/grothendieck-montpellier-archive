# How the run worked: Q118_06_118_003

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q118_06_118_003

Page: cote 118, scan 3. Written by tools/done.py from out/progress.log, 2026-12-02 10:08:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 2 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 5 |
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
| STROKE | 2 |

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
2026-12-02 09:16:33 UTC  PLACES  places=2 pictures=2 his=0 placed_by_map=2
2026-12-02 09:17:45 UTC  CROP  P01 P01_c01.jpg scan_box=643,217,728,271 size=700x445
2026-12-02 09:17:45 UTC  CROP  P01 P01_c02.jpg scan_box=738,285,815,339 size=700x491
2026-12-02 09:17:45 UTC  CROP  P02 P02_c01.jpg scan_box=512,1791,690,1976 size=674x700
2026-12-02 09:17:45 UTC  CROP  P02 P02_c02.jpg scan_box=517,1994,657,2062 size=700x340
2026-12-02 09:17:45 UTC  CROP  P02 P02_c03.jpg scan_box=1136,1411,1302,1472 size=700x257
2026-12-02 09:18:57 UTC  READINGS  places=2 letters=4 seen_sha256=4007f49e92bdd2e4f04700530785a3a40b4f29145f31d4ce61acb03cef7a2492
2026-12-02 09:19:49 UTC  CROP  P02 P02_c04.jpg scan_box=1190,1249,1383,1440 size=700x693
2026-12-02 09:21:02 UTC  APPLY  places=2 changed=2 page_sha256=e693d988e3c818be2710a5af062a19e0e703c0bed8ea8164617852a0d7497315 answers_sha256=9847327c39951d29745fe24c076c240fe2ab4a7931012239c0e79897ae52eb4a unknown_commands=0
2026-12-02 09:21:02 UTC  DONE  all conditions hold
2026-12-02 10:07:32 UTC  DONE  all conditions hold
2026-12-02 10:08:40 UTC  DONE  all conditions hold
```
