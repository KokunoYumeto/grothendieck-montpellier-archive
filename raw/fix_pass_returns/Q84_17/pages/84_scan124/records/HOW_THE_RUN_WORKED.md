# How the run worked: Q84_17_84_124

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q84_17_84_124

Page: cote 84, scan 124. Written by tools/done.py from out/progress.log, 2026-12-02 12:00:09 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:49:21 UTC  PLACES  places=7 pictures=4 his=0 placed_by_map=8
2026-12-02 11:50:54 UTC  CROP  P01 P01_c01.jpg scan_box=421,28,714,109 size=700x194
2026-12-02 11:50:54 UTC  CROP  P01 P01_c02.jpg scan_box=387,222,723,393 size=700x356
2026-12-02 11:50:54 UTC  CROP  P02 P02_c01.jpg scan_box=297,451,549,554 size=700x286
2026-12-02 11:50:54 UTC  CROP  P03 P03_c01.jpg scan_box=231,584,597,733 size=700x285
2026-12-02 11:50:54 UTC  CROP  P03 P03_c02.jpg scan_box=787,575,1089,701 size=700x292
2026-12-02 11:50:55 UTC  CROP  P03 P03_c03.jpg scan_box=522,713,812,854 size=700x340
2026-12-02 11:50:55 UTC  CROP  P04 P04_c01.jpg scan_box=325,882,682,1020 size=700x271
2026-12-02 11:50:55 UTC  CROP  P05 P05_c01.jpg scan_box=1110,1033,1408,1163 size=700x305 on=G03
2026-12-02 11:50:55 UTC  CROP  P05 P05_c02.jpg scan_box=467,1033,590,1261 size=378x700 on=G03
2026-12-02 11:50:55 UTC  CROP  P06 P06_c01.jpg scan_box=880,1315,1377,1538 size=700x314
2026-12-02 11:50:55 UTC  CROP  P06 P06_c02.jpg scan_box=897,1510,1346,1672 size=700x253
2026-12-02 11:50:56 UTC  CROP  P07 P07_c01.jpg scan_box=455,1698,888,1827 size=700x209
2026-12-02 11:50:56 UTC  CROP  P07 P07_c02.jpg scan_box=1167,1692,1669,1911 size=700x305
2026-12-02 11:50:56 UTC  CROP  P07 P07_c03.jpg scan_box=1192,1938,1607,2120 size=700x307
2026-12-02 11:52:37 UTC  READINGS  places=7 letters=14 seen_sha256=2973b151ab89c5eb0728c5ce40a6f19c7c01c1cc06d3e27c883ba3e84e8ed5f4
2026-12-02 11:54:53 UTC  CROP  P07 P07_c04.jpg scan_box=795,1690,1166,1810 size=700x226
2026-12-02 11:56:24 UTC  APPLY  places=7 changed=6 page_sha256=579f102d7e59a952c2a3fd282c5392b93c5757d3b1e247c1f9859fa5a35e42d9 answers_sha256=3693cd8754baf013c785f21524e439dc9449778c6a957e91790b4e5a4a454ef0 unknown_commands=0
2026-12-02 11:56:24 UTC  DONE  all conditions hold
2026-12-02 12:00:09 UTC  DONE  all conditions hold
```
