# How the run worked: Q12s_11_12_158

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q12s_11_12_158

Page: cote 12, scan 158. Written by tools/done.py from out/progress.log, 2026-12-02 16:05:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 1 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| low | 2 |
| medium | 8 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:58:42 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=16
2026-12-02 15:59:58 UTC  CROP  P01 P01_c01.jpg scan_box=1426,69,1675,152 size=700x233
2026-12-02 15:59:59 UTC  CROP  P02 P02_c01.jpg scan_box=1077,159,1225,229 size=700x331
2026-12-02 15:59:59 UTC  CROP  P03 P03_c01.jpg scan_box=210,272,518,349 size=700x175
2026-12-02 15:59:59 UTC  CROP  P06 P06_c01.jpg scan_box=1136,435,1434,519 size=700x197
2026-12-02 15:59:59 UTC  CROP  P07 P07_c01.jpg scan_box=519,521,802,625 size=700x257
2026-12-02 15:59:59 UTC  CROP  P07 P07_c02.jpg scan_box=655,690,823,787 size=700x404
2026-12-02 15:59:59 UTC  CROP  P09 P09_c01.jpg scan_box=1385,1282,1502,1365 size=700x497
2026-12-02 16:00:00 UTC  CROP  P12 P12_c01.jpg scan_box=654,1500,1166,1609 size=700x149
2026-12-02 16:00:00 UTC  CROP  P13 P13_c01.jpg scan_box=644,1707,1112,1839 size=700x197
2026-12-02 16:00:00 UTC  CROP  P13 P13_c02.jpg scan_box=1168,1693,1405,1788 size=700x281
2026-12-02 16:00:00 UTC  CROP  P15 P15_c01.jpg scan_box=933,1978,1567,2082 size=700x115
2026-12-02 16:00:00 UTC  CROP  P17 P17_c01.jpg scan_box=1246,1107,1673,1218 size=700x182 on=G03
2026-12-02 16:00:00 UTC  CROP  X01 X01_c01.jpg scan_box=814,255,1040,320 size=700x201 on=G01
2026-12-02 16:01:43 UTC  READINGS  places=10 letters=10 seen_sha256=8c705d35a47c342b0636db9a19c2cc19bf066a3ca29cc89c6b04288073f4da27
2026-12-02 16:03:30 UTC  CROP  X02 X02_c01.jpg scan_box=207,377,310,470 size=700x632 on=G01
2026-12-02 16:03:30 UTC  CROP  X03 X03_c01.jpg scan_box=469,492,625,557 size=700x292 on=G02
2026-12-02 16:05:44 UTC  APPLY  places=10 changed=9 page_sha256=5dded507b6c00d9402c6345ee2681addf1bfd6ab437a313c9368cb85db72cd6e answers_sha256=d47f60078ef42f73abcb48106a73874978ac9c659524b7b7a17321f47e3ebed7 unknown_commands=0
2026-12-02 16:05:44 UTC  DONE  all conditions hold
```
