# How the run worked: Q83_01_83_185

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q83_01_83_185

Page: cote 83, scan 185. Written by tools/done.py from out/progress.log, 2026-12-02 19:28:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 4 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 10 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 5 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:24:23 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=11
2026-12-02 19:25:21 UTC  CROP  P01 P01_c01.jpg scan_box=429,90,571,156 size=700x325
2026-12-02 19:25:22 UTC  CROP  P02 P02_c01.jpg scan_box=658,178,784,252 size=700x411
2026-12-02 19:25:22 UTC  CROP  P02 P02_c02.jpg scan_box=1294,194,1668,330 size=700x255
2026-12-02 19:25:23 UTC  CROP  P03 P03_c01.jpg scan_box=543,579,825,678 size=700x246
2026-12-02 19:25:23 UTC  CROP  P03 P03_c02.jpg scan_box=832,560,1039,692 size=700x446
2026-12-02 19:25:24 UTC  CROP  P04 P04_c01.jpg scan_box=609,728,876,821 size=700x244
2026-12-02 19:25:24 UTC  CROP  P05 P05_c01.jpg scan_box=664,842,969,967 size=700x287
2026-12-02 19:25:24 UTC  CROP  P06 P06_c01.jpg scan_box=697,1074,802,1184 size=668x700
2026-12-02 19:25:25 UTC  CROP  P06 P06_c02.jpg scan_box=953,1132,1130,1237 size=700x415
2026-12-02 19:25:25 UTC  CROP  P07 P07_c01.jpg scan_box=1150,1578,1373,1717 size=700x436
2026-12-02 19:25:26 UTC  CROP  P08 P08_c01.jpg scan_box=878,1725,1098,1817 size=700x293
2026-12-02 19:25:26 UTC  CROP  P09 P09_c01.jpg scan_box=602,1859,825,2024 size=700x518
2026-12-02 19:25:40 UTC  CROP  P12 P12_c01.jpg scan_box=1270,171,1674,336 size=700x286 on=page.jpg
2026-12-02 19:26:18 UTC  READINGS  places=11 letters=21 seen_sha256=eab76b250e7c0a806d1e46414293b748aa0bee150cd7080e429c317a2f45668b
2026-12-02 19:27:09 UTC  CROP  P02 P02_c03.jpg scan_box=436,185,574,258 size=700x370
2026-12-02 19:28:34 UTC  APPLY  places=11 changed=5 page_sha256=432d06ab3af6fc9bf3e375f782de88182f3911a398d2ad4bf1b7e20c4ca1f6b9 answers_sha256=c72b11dbe7b060043c86d66aacc759f7da4d4dd1406f2698f7f4528d29096a83 unknown_commands=0
2026-12-02 19:28:35 UTC  DONE  all conditions hold
```
