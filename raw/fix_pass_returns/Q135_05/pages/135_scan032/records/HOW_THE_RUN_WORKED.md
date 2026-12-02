# How the run worked: Q135_05_135_032

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q135_05_135_032

Page: cote 135, scan 32. Written by tools/done.py from out/progress.log, 2026-12-02 12:04:04 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 1 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 2 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:49:55 UTC  PLACES  places=6 pictures=2 his=0 placed_by_map=6
2026-12-02 11:51:47 UTC  CROP  P01 P01_c01.jpg scan_box=12,8,688,399 size=700x405
2026-12-02 11:51:48 UTC  CROP  P01 P01_c02.jpg scan_box=1002,14,1665,614 size=700x633
2026-12-02 11:51:48 UTC  CROP  P01 P01_c03.jpg scan_box=388,289,971,918 size=649x700
2026-12-02 11:51:48 UTC  CROP  P01 P01_c04.jpg scan_box=966,565,1633,968 size=700x423
2026-12-02 11:51:48 UTC  CROP  P02 P02_c01.jpg scan_box=780,1227,1340,1367 size=700x175 on=G01
2026-12-02 11:51:48 UTC  CROP  P03 P03_c01.jpg scan_box=670,1438,1382,1555 size=700x115 on=G01
2026-12-02 11:51:49 UTC  CROP  P04 P04_c01.jpg scan_box=849,1742,1088,1836 size=700x275
2026-12-02 11:51:49 UTC  CROP  P05 P05_c01.jpg scan_box=106,1963,536,2062 size=700x161
2026-12-02 11:51:49 UTC  CROP  P06 P06_c01.jpg scan_box=1117,2126,1434,2328 size=700x446
2026-12-02 11:51:49 UTC  CROP  P06 P06_c02.jpg scan_box=680,2061,1082,2292 size=700x402
2026-12-02 11:56:07 UTC  READINGS  places=6 letters=12 seen_sha256=16cac6ec011298f2bd86fb2550a91ad525dbb73ccf59452681612e6ca72572ab
2026-12-02 12:01:57 UTC  APPLY  places=6 changed=5 page_sha256=b49104ec03fa2e2b416dd01c90ae17045f7a7958ea0a25eb6128d3ff41345b3c answers_sha256=25f437aa6151931c5d2c9d84ba1deebce3e1b4d4ab80a9ff378209bd809e7a2d unknown_commands=0
2026-12-02 12:01:57 UTC  DONE  all conditions hold
2026-12-02 12:04:04 UTC  DONE  all conditions hold
```
