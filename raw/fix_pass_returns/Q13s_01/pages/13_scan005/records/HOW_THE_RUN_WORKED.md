# How the run worked: Q13s_01_13_005

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q13s_01_13_005

Page: cote 13, scan 5. Written by tools/done.py from out/progress.log, 2026-12-02 15:43:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 1 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:38:57 UTC  PLACES  places=9 pictures=6 his=0 placed_by_map=18
2026-12-02 15:40:33 UTC  CROP  P01 P01_c01.jpg scan_box=455,52,535,111 size=700x516
2026-12-02 15:40:34 UTC  CROP  P03 P03_c01.jpg scan_box=1151,222,1585,326 size=700x168
2026-12-02 15:40:34 UTC  CROP  P05 P05_c01.jpg scan_box=434,496,535,563 size=700x464
2026-12-02 15:40:34 UTC  CROP  P07 P07_c01.jpg scan_box=791,900,1120,997 size=700x206
2026-12-02 15:40:35 UTC  CROP  P08 P08_c01.jpg scan_box=609,1032,769,1142 size=700x481
2026-12-02 15:40:35 UTC  CROP  P09 P09_c01.jpg scan_box=1294,1115,1539,1218 size=700x294
2026-12-02 15:40:36 UTC  CROP  P12 P12_c01.jpg scan_box=257,1492,418,1579 size=700x378
2026-12-02 15:40:36 UTC  CROP  P14 P14_c01.jpg scan_box=1394,1456,1610,1536 size=700x259
2026-12-02 15:40:37 UTC  CROP  P17 P17_c01.jpg scan_box=454,2011,590,2082 size=700x365
2026-12-02 15:40:37 UTC  CROP  X01 X01_c01.jpg scan_box=1382,668,1531,738 size=700x329 on=G03
2026-12-02 15:40:37 UTC  CROP  P11 P11_c01.jpg scan_box=1554,1326,1638,1404 size=700x650 on=G04
2026-12-02 15:41:25 UTC  READINGS  places=9 letters=9 seen_sha256=5b392f1059b13c1e42e09705677dbec85f55529d4e4309c8e5c5cccbb422ed2f
2026-12-02 15:43:24 UTC  APPLY  places=9 changed=5 page_sha256=6748d61fd7aaeff4e4e236cd8c5ca58431075cd447a637ff507b0af32aceff58 answers_sha256=52fbc54d085b300911cbe120fd681345bcc341c8a6210cde8005104aa2ef62e2 unknown_commands=0
2026-12-02 15:43:24 UTC  DONE  all conditions hold
```
