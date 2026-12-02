# How the run worked: Q126_03_126_015

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q126_03_126_015

Page: cote 126, scan 15. Written by tools/done.py from out/progress.log, 2026-12-02 12:01:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 1 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| SKELETON | 4 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:50:02 UTC  PLACES  places=9 pictures=2 his=0 placed_by_map=9
2026-12-02 11:50:39 UTC  CROP  P01 P01_c01.jpg scan_box=270,96,1010,168 size=700x68
2026-12-02 11:50:40 UTC  CROP  P01 P01_c02.jpg scan_box=939,258,1462,341 size=700x111
2026-12-02 11:50:40 UTC  CROP  P02 P02_c01.jpg scan_box=266,364,492,562 size=700x613
2026-12-02 11:50:40 UTC  CROP  P03 P03_c01.jpg scan_box=749,402,906,491 size=700x397
2026-12-02 11:50:40 UTC  CROP  P04 P04_c01.jpg scan_box=1354,398,1627,463 size=700x167
2026-12-02 11:50:40 UTC  CROP  P05 P05_c01.jpg scan_box=873,495,1028,574 size=700x357
2026-12-02 11:50:40 UTC  CROP  P06 P06_c01.jpg scan_box=1333,494,1435,571 size=700x528
2026-12-02 11:50:41 UTC  CROP  P07 P07_c01.jpg scan_box=1591,584,1683,676 size=700x700
2026-12-02 11:50:41 UTC  CROP  P08 P08_c01.jpg scan_box=841,699,1189,777 size=700x157
2026-12-02 11:50:41 UTC  CROP  P09 P09_c01.jpg scan_box=435,909,585,1027 size=700x551 on=page.jpg
2026-12-02 11:51:29 UTC  READINGS  places=9 letters=18 seen_sha256=da3619adafb09d4bff3a4a75475fbf1ea4b255fd1dab4eb1a0a6b3dbf483592f
2026-12-02 11:52:07 UTC  CROP  P01 P01_c03.jpg scan_box=824,106,1022,171 size=700x230
2026-12-02 11:53:04 UTC  APPLY  places=9 changed=2 page_sha256=0a77dbc4813df268ba4bddeca33b0c12dc2b6b1ae552efe6706859d5f618c2bd answers_sha256=463bc0ebe8b69b9eea546cbf72a71afb5948e69437b4336ecc2f046c60e1f14e unknown_commands=0
2026-12-02 11:53:04 UTC  DONE  all conditions hold
2026-12-02 12:01:54 UTC  DONE  all conditions hold
```
