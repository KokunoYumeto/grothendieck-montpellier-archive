# How the run worked: Q33_05_33_078

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q33_05_33_078

Page: cote 33, scan 78. Written by tools/done.py from out/progress.log, 2026-12-02 13:05:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 2 |
| open | 1 |

| decided by | places |
|---|---|
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 3 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:44:38 UTC  PLACES  places=7 pictures=3 his=0 placed_by_map=11
2026-12-02 12:45:37 UTC  CROP  P02 P02_c01.jpg scan_box=1295,59,1482,185 size=700x472
2026-12-02 12:45:37 UTC  CROP  P03 P03_c01.jpg scan_box=673,211,1047,271 size=700x112
2026-12-02 12:45:37 UTC  CROP  P04 P04_c01.jpg scan_box=472,246,1001,439 size=700x255
2026-12-02 12:45:37 UTC  CROP  P04 P04_c02.jpg scan_box=1211,295,1670,428 size=700x203 on=page.jpg
2026-12-02 12:45:38 UTC  CROP  P04 P04_c03.jpg scan_box=851,557,1059,738 size=700x609 on=G02
2026-12-02 12:45:38 UTC  CROP  P04 P04_c04.jpg scan_box=1261,485,1674,637 size=700x258 on=page.jpg
2026-12-02 12:45:38 UTC  CROP  P05 P05_c01.jpg scan_box=274,830,423,927 size=700x456
2026-12-02 12:45:38 UTC  CROP  P09 P09_c01.jpg scan_box=1064,1027,1236,1094 size=700x273
2026-12-02 12:45:38 UTC  CROP  P10 P10_c01.jpg scan_box=299,1152,437,1241 size=700x451
2026-12-02 12:46:46 UTC  READINGS  places=7 letters=14 seen_sha256=69da4b100d373e88c7dfd43fd3e500c779bc097be421c30a72090a3abae59181
2026-12-02 12:48:33 UTC  APPLY  places=7 changed=3 page_sha256=b97f63241226a66d397c1fedc5fee285e4aa49884abef08982ab1ee1cf8985bb answers_sha256=231323d938949a60808acdfa27b3495c89ba94658b582146692a5da8150ec42a unknown_commands=0
2026-12-02 12:48:33 UTC  DONE  all conditions hold
2026-12-02 13:05:29 UTC  DONE  all conditions hold
```
