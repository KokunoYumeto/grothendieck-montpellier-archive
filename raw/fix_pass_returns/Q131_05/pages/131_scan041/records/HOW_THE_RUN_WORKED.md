# How the run worked: Q131_05_131_041

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q131_05_131_041

Page: cote 131, scan 41. Written by tools/done.py from out/progress.log, 2026-12-02 09:43:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 2 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:31:49 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=9
2026-12-02 09:33:05 UTC  CROP  P01 P01_c01.jpg scan_box=1035,73,1413,159 size=700x159
2026-12-02 09:33:05 UTC  CROP  P02 P02_c01.jpg scan_box=274,145,515,271 size=700x366 on=page.jpg
2026-12-02 09:33:05 UTC  CROP  P03 P03_c01.jpg scan_box=1242,371,1346,440 size=700x464
2026-12-02 09:33:05 UTC  CROP  P04 P04_c01.jpg scan_box=1270,465,1649,614 size=700x275 on=page.jpg
2026-12-02 09:33:05 UTC  CROP  P05 P05_c01.jpg scan_box=323,580,737,722 size=700x240
2026-12-02 09:33:06 UTC  CROP  P06 P06_c01.jpg scan_box=1025,616,1299,700 size=700x215
2026-12-02 09:33:06 UTC  CROP  P07 P07_c01.jpg scan_box=1018,695,1280,767 size=700x192
2026-12-02 09:33:06 UTC  CROP  P09 P09_c01.jpg scan_box=633,1175,728,1245 size=700x516
2026-12-02 09:34:35 UTC  CROP  P04 P04_c02.jpg scan_box=1473,503,1588,603 size=700x609 on=page.jpg
2026-12-02 09:34:36 UTC  CROP  P07 P07_c02.jpg scan_box=1093,694,1174,751 size=700x493
2026-12-02 09:35:23 UTC  READINGS  places=8 letters=15 seen_sha256=03d410ae58572fa35cddfd8cc151702d5764c1f553f8aaffb60bdd73300de19b
2026-12-02 09:38:43 UTC  CROP  X01 X01_c01.jpg scan_box=731,97,818,138 size=700x330 on=G01
2026-12-02 09:40:05 UTC  APPLY  places=8 changed=6 page_sha256=73d3ec5ac4639f5026c2b6ccb91f86c61ab46c1902bb0ddb6f94587f8239b7fc answers_sha256=1e07f9be6704da5058974643ddda223b2f1b764c1cd7cf101ca7d0b956e531d0 unknown_commands=0
2026-12-02 09:40:05 UTC  DONE  all conditions hold
2026-12-02 09:42:19 UTC  APPLY  places=8 changed=6 page_sha256=73d3ec5ac4639f5026c2b6ccb91f86c61ab46c1902bb0ddb6f94587f8239b7fc answers_sha256=960466ef4449df2cf8b9ef25f0b8a1d649ae2668ac74233de24d2f555958ff81 unknown_commands=0
2026-12-02 09:42:19 UTC  DONE  all conditions hold
2026-12-02 09:43:19 UTC  DONE  all conditions hold
```
