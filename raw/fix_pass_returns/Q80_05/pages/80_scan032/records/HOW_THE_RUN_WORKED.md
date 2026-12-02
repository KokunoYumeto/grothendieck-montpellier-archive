# How the run worked: Q80_05_80_032

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q80_05_80_032

Page: cote 80, scan 32. Written by tools/done.py from out/progress.log, 2026-12-02 13:29:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 2 |

| decided by | places |
|---|---|
| PAGE | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:44:39 UTC  PLACES  places=7 pictures=5 his=0 placed_by_map=14
2026-12-02 12:45:54 UTC  CROP  P04 P04_c01.jpg scan_box=573,350,777,453 size=700x353
2026-12-02 12:45:55 UTC  CROP  P05 P05_c01.jpg scan_box=1246,693,1567,774 size=700x177
2026-12-02 12:45:55 UTC  CROP  P06 P06_c01.jpg scan_box=180,923,386,979 size=700x190
2026-12-02 12:45:56 UTC  CROP  P07 P07_c01.jpg scan_box=417,1212,897,1281 size=700x101
2026-12-02 12:45:56 UTC  CROP  P07 P07_c02.jpg scan_box=1084,1350,1550,1429 size=700x119
2026-12-02 12:45:56 UTC  CROP  P08 P08_c01.jpg scan_box=177,1469,520,1543 size=700x151
2026-12-02 12:45:57 UTC  CROP  P13 P13_c01.jpg scan_box=1068,2165,1320,2238 size=700x203
2026-12-02 12:45:58 UTC  CROP  P14 P14_c01.jpg scan_box=920,2228,1378,2294 size=700x101
2026-12-02 12:46:48 UTC  CROP  P08 P08_c02.jpg scan_box=1130,1651,1243,1698 size=700x291 on=G04
2026-12-02 12:46:52 UTC  CROP  P08 P08_c03.jpg scan_box=212,223,372,272 size=700x214 on=G01
2026-12-02 12:47:46 UTC  READINGS  places=7 letters=14 seen_sha256=3d731e2ac7793945991e73c67783cc0c5dc84f7f9bfd1b4e31959281e08e9d97
2026-12-02 12:48:28 UTC  CROP  P14 P14_c02.jpg scan_box=951,2241,1295,2329 size=700x179
2026-12-02 12:48:29 UTC  CROP  P06 P06_c02.jpg scan_box=1433,807,1672,911 size=700x305 on=page.jpg
2026-12-02 12:50:03 UTC  APPLY  places=7 changed=2 page_sha256=3e0ef3e33860bb4bfe84f00704ccecc161b0cda9ef56235a458b38a9302e4009 answers_sha256=7a9f02042f356a067f7fb7da06a7c34a9a597bca37503a9e53e8f98364debbd0 unknown_commands=0
2026-12-02 12:50:04 UTC  DONE  all conditions hold
2026-12-02 13:29:19 UTC  DONE  all conditions hold
```
