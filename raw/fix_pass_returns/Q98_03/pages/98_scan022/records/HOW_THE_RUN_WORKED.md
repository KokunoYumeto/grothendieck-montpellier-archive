# How the run worked: Q98_03_98_022

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q98_03_98_022

Page: cote 98, scan 22. Written by tools/done.py from out/progress.log, 2026-12-02 12:44:12 UTC.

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
| mine | 1 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 1 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:56:47 UTC  PLACES  places=4 pictures=3 his=0 placed_by_map=5
2026-12-02 11:57:55 UTC  CROP  P01 P01_c01.jpg scan_box=515,79,648,170 size=700x479
2026-12-02 11:57:55 UTC  CROP  P02 P02_c01.jpg scan_box=98,279,527,369 size=700x147
2026-12-02 11:57:55 UTC  CROP  P03 P03_c01.jpg scan_box=1371,875,1502,974 size=700x529
2026-12-02 11:57:55 UTC  CROP  P03 P03_c02.jpg scan_box=1309,1280,1549,1379 size=700x289
2026-12-02 11:57:56 UTC  CROP  P03 P03_c03.jpg scan_box=1105,1472,1390,1584 size=700x275
2026-12-02 11:57:56 UTC  CROP  P04 P04_c01.jpg scan_box=239,1087,496,1215 size=700x349
2026-12-02 11:57:56 UTC  CROP  P05 P05_c01.jpg scan_box=133,1552,433,1904 size=597x700
2026-12-02 11:58:48 UTC  READINGS  places=4 letters=8 seen_sha256=b6d4f14ec72dd5b41b79c1d0b4142a3664ed86a144ddb5c8a15ca2bab3b0c7b2
2026-12-02 12:00:18 UTC  APPLY  places=4 changed=3 page_sha256=24bb6aa5572e5a5f3cd15c894e042aed85e974c929ba93121e0e170f1786d371 answers_sha256=a19bafb20dace77254bc7128624304450442b161fc6455c4047fb19b0dc2d278 unknown_commands=0
2026-12-02 12:00:18 UTC  DONE  all conditions hold
2026-12-02 12:44:12 UTC  DONE  all conditions hold
```
