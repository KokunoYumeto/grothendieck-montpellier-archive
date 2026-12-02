# How the run worked: Q94_02_94_011

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q94_02_94_011

Page: cote 94, scan 11. Written by tools/done.py from out/progress.log, 2026-12-02 12:58:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 5 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:30:02 UTC  PLACES  places=12 pictures=6 his=0 placed_by_map=26
2026-12-02 12:30:58 UTC  CROP  P01 P01_c01.jpg scan_box=1182,34,1430,108 size=700x209
2026-12-02 12:30:58 UTC  CROP  P04 P04_c01.jpg scan_box=49,87,777,202 size=700x111 on=page.jpg
2026-12-02 12:30:59 UTC  CROP  P09 P09_c01.jpg scan_box=205,768,295,847 size=700x614
2026-12-02 12:30:59 UTC  CROP  P10 P10_c01.jpg scan_box=492,746,792,852 size=700x247
2026-12-02 12:30:59 UTC  CROP  P10 P10_c02.jpg scan_box=892,769,1072,859 size=700x350
2026-12-02 12:30:59 UTC  CROP  P12 P12_c01.jpg scan_box=234,898,488,988 size=700x248
2026-12-02 12:30:59 UTC  CROP  P13 P13_c01.jpg scan_box=464,893,544,993 size=560x700
2026-12-02 12:31:00 UTC  CROP  P17 P17_c01.jpg scan_box=890,1102,1057,1205 size=700x432
2026-12-02 12:31:00 UTC  CROP  P19 P19_c01.jpg scan_box=286,1502,584,1583 size=700x190
2026-12-02 12:31:00 UTC  CROP  P20 P20_c01.jpg scan_box=631,1587,981,1698 size=700x222
2026-12-02 12:31:00 UTC  CROP  P22 P22_c01.jpg scan_box=414,1793,527,1858 size=700x403
2026-12-02 12:31:01 UTC  CROP  P30 P30_c01.jpg scan_box=31,1653,284,1954 size=588x700
2026-12-02 12:31:47 UTC  CROP  P20 P20_c02.jpg scan_box=925,1587,1538,1692 size=700x120
2026-12-02 12:31:47 UTC  CROP  P30 P30_c02.jpg scan_box=3,1637,320,2007 size=600x700 on=page.jpg
2026-12-02 12:32:31 UTC  READINGS  places=12 letters=24 seen_sha256=d23fde0b5bc1a254c6528b033490ba8d4b70d5cd3588d1882f7108226838212c
2026-12-02 12:34:33 UTC  APPLY  places=12 changed=6 page_sha256=b39d0d925f466555e3ae6d7578079973936c90847c880a421da65c99e8eb985f answers_sha256=ba5accdf99a275fa176c6b4b08212f40029eb8f527d41575b2aebd7f051fd726 unknown_commands=0
2026-12-02 12:34:34 UTC  DONE  all conditions hold
2026-12-02 12:45:35 UTC  APPLY  places=12 changed=6 page_sha256=b39d0d925f466555e3ae6d7578079973936c90847c880a421da65c99e8eb985f answers_sha256=e22969ad7780bbd07ab7061a405caf98eaad5e67b5b1a6d9163b68fe521b270f unknown_commands=0
2026-12-02 12:45:35 UTC  DONE  all conditions hold
2026-12-02 12:58:20 UTC  DONE  all conditions hold
```
