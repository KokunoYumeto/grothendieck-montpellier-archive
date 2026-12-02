# How the run worked: Q119_03_119_257

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q119_03_119_257

Page: cote 119, scan 257. Written by tools/done.py from out/progress.log, 2026-12-02 19:45:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 5 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| SKELETON | 6 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 1 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| kept, on a close-up | 2 |
| kept, without a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:36:20 UTC  PLACES  places=7 pictures=6 his=0 placed_by_map=9
2026-12-02 19:37:01 UTC  CROP  P01 P01_c01.jpg scan_box=1329,370,1470,426 size=700x278
2026-12-02 19:37:02 UTC  CROP  P03 P03_c01.jpg scan_box=318,622,490,677 size=700x224
2026-12-02 19:37:03 UTC  CROP  P04 P04_c01.jpg scan_box=713,625,874,677 size=700x226
2026-12-02 19:37:03 UTC  CROP  P05 P05_c01.jpg scan_box=1329,1004,1484,1056 size=700x235
2026-12-02 19:37:04 UTC  CROP  X01 X01_c01.jpg scan_box=771,1670,987,1710 size=700x130 on=G06
2026-12-02 19:37:49 UTC  READINGS  places=7 letters=13 seen_sha256=d6db574b57863c2d34acf43dfade7cedae10b96046cabf9f8ea6b767b8c1ecac
2026-12-02 19:38:29 UTC  CROP  P05 P05_c02.jpg scan_box=1388,998,1441,1046 size=700x634
2026-12-02 19:38:29 UTC  CROP  P05 P05_c03.jpg scan_box=841,998,895,1046 size=700x622
2026-12-02 19:39:50 UTC  APPLY  places=7 changed=0 page_sha256=7aa9374578a02aecfe06875dcd725939675c4f5bfd6a8b1e775a17f9b3c7b48d answers_sha256=76c47ba1e0451aeba3aa30da85c6cffdedaef1e3b289f23630008c6642833301 unknown_commands=0
2026-12-02 19:39:50 UTC  DONE  all conditions hold
2026-12-02 19:45:16 UTC  DONE  all conditions hold
```
