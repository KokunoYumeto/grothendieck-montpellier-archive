# How the run worked: Q26sm_04_26_004

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q26sm_04_26_004

Page: cote 26, scan 4. Written by tools/done.py from out/progress.log, 2026-12-02 15:49:37 UTC.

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

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:43:56 UTC  PLACES  places=2 pictures=2 his=0 placed_by_map=2
2026-12-02 15:45:12 UTC  CROP  P01 P01_c01.jpg scan_box=1419,42,1511,103 size=700x464
2026-12-02 15:45:12 UTC  CROP  P02 P02_c01.jpg scan_box=893,1415,1222,1493 size=700x166
2026-12-02 15:45:13 UTC  CROP  P02 P02_c02.jpg scan_box=1480,1744,1622,1848 size=700x513
2026-12-02 15:45:13 UTC  CROP  P02 P02_c03.jpg scan_box=675,603,856,674 size=700x275
2026-12-02 15:46:19 UTC  READINGS  places=2 letters=3 seen_sha256=9f454f2bc69ede869e6fe9af6192b10d02dd05f9beb0535b2906a56ae29a8176
2026-12-02 15:49:37 UTC  APPLY  places=2 changed=0 page_sha256=28a83113a36c6bcd5ea8380febd728efcd4451071e11c648f9fea9f9f4f84689 answers_sha256=2fbc16651a82966d18c07a86da9a3fcb31197efb033a98653c53351f5ceaee2d unknown_commands=0
2026-12-02 15:49:37 UTC  DONE  all conditions hold
```
