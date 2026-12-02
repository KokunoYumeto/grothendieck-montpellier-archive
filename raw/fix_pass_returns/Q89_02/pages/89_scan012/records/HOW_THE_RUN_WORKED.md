# How the run worked: Q89_02_89_012

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q89_02_89_012

Page: cote 89, scan 12. Written by tools/done.py from out/progress.log, 2026-12-02 12:44:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 3 |
| SENSE | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 9 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:36:21 UTC  PLACES  places=10 pictures=6 his=0 placed_by_map=10
2026-12-02 12:37:20 UTC  CROP  P01 P01_c01.jpg scan_box=696,74,764,129 size=700x566
2026-12-02 12:37:20 UTC  CROP  P02 P02_c01.jpg scan_box=620,158,970,278 size=700x240
2026-12-02 12:37:20 UTC  CROP  P02 P02_c02.jpg scan_box=188,390,566,560 size=700x315
2026-12-02 12:37:20 UTC  CROP  P02 P02_c03.jpg scan_box=1069,402,1507,569 size=700x267
2026-12-02 12:37:21 UTC  CROP  P04 P04_c01.jpg scan_box=1159,861,1217,919 size=700x700
2026-12-02 12:37:21 UTC  CROP  P05 P05_c01.jpg scan_box=633,1147,766,1232 size=700x447
2026-12-02 12:37:21 UTC  CROP  P05 P05_c02.jpg scan_box=1032,1127,1288,1224 size=700x265
2026-12-02 12:37:21 UTC  CROP  P06 P06_c01.jpg scan_box=1111,1587,1493,1711 size=700x227
2026-12-02 12:37:22 UTC  CROP  P07 P07_c01.jpg scan_box=907,1842,964,1899 size=700x700
2026-12-02 12:37:22 UTC  CROP  P08 P08_c01.jpg scan_box=633,1914,870,2010 size=700x284
2026-12-02 12:37:22 UTC  CROP  P09 P09_c01.jpg scan_box=648,2077,944,2181 size=700x246
2026-12-02 12:37:22 UTC  CROP  P10 P10_c01.jpg scan_box=1260,2184,1644,2319 size=700x246
2026-12-02 12:37:23 UTC  CROP  P11 P11_c01.jpg scan_box=11,2269,112,2349 size=700x554 on=page.jpg
2026-12-02 12:38:05 UTC  READINGS  places=10 letters=18 seen_sha256=8bd0feb4bcf404f0791d28e1a8a10f6992a38d4cace18cadacecb798a6596b5d
2026-12-02 12:39:34 UTC  CROP  P11 P11_c02.jpg scan_box=589,1232,937,1317 size=700x171 on=G03
2026-12-02 12:40:44 UTC  APPLY  places=10 changed=3 page_sha256=ae875aee682e8e5fb1f86959a1e9d9a4eea25216c777e265cd9914cb6f4d762b answers_sha256=cfd5f545d770c522dc16befb04991c7cec29449453ce43b845dd531696c0313d unknown_commands=0
2026-12-02 12:40:45 UTC  DONE  all conditions hold
2026-12-02 12:44:49 UTC  DONE  all conditions hold
```
