# How the run worked: Q158_13_158_076

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q158_13_158_076

Page: cote 158, scan 76. Written by tools/done.py from out/progress.log, 2026-12-02 19:43:58 UTC.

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
| a letter | 3 |
| mine | 1 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:32:27 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=8
2026-12-02 19:33:20 UTC  CROP  P01 P01_c01.jpg scan_box=355,242,418,324 size=538x700
2026-12-02 19:33:21 UTC  CROP  P02 P02_c01.jpg scan_box=465,533,629,595 size=700x265
2026-12-02 19:33:21 UTC  CROP  P02 P02_c02.jpg scan_box=976,547,1065,634 size=700x684
2026-12-02 19:33:23 UTC  CROP  P03 P03_c01.jpg scan_box=980,720,1300,1034 size=700x687
2026-12-02 19:33:23 UTC  CROP  P03 P03_c02.jpg scan_box=535,984,736,1163 size=700x623
2026-12-02 19:33:24 UTC  CROP  P04 P04_c01.jpg scan_box=1298,967,1436,1081 size=700x578 on=G03
2026-12-02 19:33:25 UTC  CROP  P05 P05_c01.jpg scan_box=213,1343,519,1486 size=700x327
2026-12-02 19:33:27 UTC  CROP  P06 P06_c01.jpg scan_box=1270,1537,1388,1635 size=700x581 on=G04
2026-12-02 19:33:28 UTC  CROP  P07 P07_c01.jpg scan_box=1384,1529,1667,1630 size=700x250
2026-12-02 19:33:29 UTC  CROP  P08 P08_c01.jpg scan_box=87,1494,631,1934 size=700x566 on=page.jpg
2026-12-02 19:34:24 UTC  READINGS  places=8 letters=16 seen_sha256=a0c10b0f75dee2e0cc344d08ee1eced315ffb7ba643edff8561113804c98f98d
2026-12-02 19:35:14 UTC  CROP  P03 P03_c03.jpg scan_box=382,1020,468,1126 size=568x700
2026-12-02 19:36:11 UTC  APPLY  places=8 changed=4 page_sha256=d19f623c7e0fcd088d64d2c3ab22e14fc120547d5d1df970695ff6d7a4343e36 answers_sha256=d47beec01c4fa22253844f30bb60e58a79ad67cee35d759aff3063509d8c1413 unknown_commands=0
2026-12-02 19:36:11 UTC  DONE  all conditions hold
2026-12-02 19:43:58 UTC  DONE  all conditions hold
```
