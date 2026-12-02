# How the run worked: Q62_05_62_077

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q62_05_62_077

Page: cote 62, scan 77. Written by tools/done.py from out/progress.log, 2026-12-02 10:07:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 2 |
| medium | 6 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:32:03 UTC  PLACES  places=8 pictures=6 his=0 placed_by_map=6
2026-12-02 09:33:48 UTC  CROP  P01 P01_c01.jpg scan_box=922,157,1349,289 size=700x216
2026-12-02 09:33:48 UTC  CROP  P02 P02_c01.jpg scan_box=462,516,1151,590 size=700x75
2026-12-02 09:33:49 UTC  CROP  P03 P03_c01.jpg scan_box=364,578,591,801 size=700x688
2026-12-02 09:33:49 UTC  CROP  P04 P04_c01.jpg scan_box=424,856,833,1014 size=700x270
2026-12-02 09:33:49 UTC  CROP  P05 P05_c01.jpg scan_box=824,1233,1120,1336 size=700x244
2026-12-02 09:33:49 UTC  CROP  P06 P06_c01.jpg scan_box=1426,1856,1601,1934 size=700x312
2026-12-02 09:33:49 UTC  CROP  P07 P07_c01.jpg scan_box=216,1193,376,1319 size=700x551 on=page.jpg
2026-12-02 09:33:49 UTC  CROP  P08 P08_c01.jpg scan_box=0,1410,471,1992 size=566x700 on=page.jpg
2026-12-02 09:34:39 UTC  CROP  P05 P05_c02.jpg scan_box=1430,1332,1596,1412 size=700x337
2026-12-02 09:35:13 UTC  READINGS  places=8 letters=16 seen_sha256=0037f0233acbd0dd7089bc0ad6e06b876d6a4ce1323225763b826c2b801891a5
2026-12-02 09:36:29 UTC  CROP  P06 P06_c02.jpg scan_box=844,1654,1063,1728 size=700x237
2026-12-02 09:38:39 UTC  APPLY  places=8 changed=6 page_sha256=bee68230c7424548931ff1bb8887f9e7672bda18f4cae0c8bcb21700fdfc2e57 answers_sha256=f7ef04fa56ade3fca06965af2d05f6f771937ffb5417b53c0b12f12aeeee4ca8 unknown_commands=0
2026-12-02 09:38:40 UTC  DONE  all conditions hold
2026-12-02 10:05:29 UTC  DONE  all conditions hold
2026-12-02 10:07:10 UTC  DONE  all conditions hold
```
