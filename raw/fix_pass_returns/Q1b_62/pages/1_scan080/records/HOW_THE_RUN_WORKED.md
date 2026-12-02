# How the run worked: Q1b_62_1_080

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q1b_62_1_080

Page: cote 1, scan 80. Written by tools/done.py from out/progress.log, 2026-12-02 13:24:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 1 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:54:20 UTC  PLACES  places=10 pictures=6 his=1 placed_by_map=8
2026-12-02 12:56:40 UTC  CROP  P01 P01_c01.jpg scan_box=527,125,772,187 size=700x177
2026-12-02 12:56:40 UTC  CROP  P02 P02_c01.jpg scan_box=1255,417,1333,478 size=700x547
2026-12-02 12:56:41 UTC  CROP  P03 P03_c01.jpg scan_box=277,470,628,566 size=700x191
2026-12-02 12:56:41 UTC  CROP  P04 P04_c01.jpg scan_box=291,858,746,934 size=700x117
2026-12-02 12:56:41 UTC  CROP  P05 P05_c01.jpg scan_box=1014,1482,1390,1617 size=700x251
2026-12-02 12:56:41 UTC  CROP  P06 P06_c01.jpg scan_box=469,1673,744,1749 size=700x193
2026-12-02 12:56:42 UTC  CROP  P07 P07_c01.jpg scan_box=1050,1762,1254,1823 size=700x209
2026-12-02 12:56:42 UTC  CROP  P08 P08_c01.jpg scan_box=629,1873,1010,1957 size=700x154
2026-12-02 12:56:42 UTC  CROP  P09 P09_c01.jpg scan_box=34,376,289,803 size=418x700
2026-12-02 12:56:43 UTC  CROP  P10 P10_c01.jpg scan_box=41,15,289,399 size=452x700
2026-12-02 12:57:38 UTC  CROP  P04 P04_c02.jpg scan_box=623,862,763,937 size=700x375
2026-12-02 12:57:39 UTC  CROP  P03 P03_c02.jpg scan_box=1103,490,1370,563 size=700x191
2026-12-02 13:00:17 UTC  READINGS  places=10 letters=19 seen_sha256=f25f26a0681fb7c0bbcf28704b750f7f782233c37039c81bd9fa6fcd1e251fae
2026-12-02 13:01:35 UTC  CROP  P04 P04_c03.jpg scan_box=1109,855,1492,941 size=700x157
2026-12-02 13:04:49 UTC  APPLY  places=10 changed=2 page_sha256=4735976fd4eee24c019871a2730f4b0ad23130110ef2c7a5b380d96d91d7351d answers_sha256=9c0d4bd52b07cf7b0cbc67d11e3d378077d387263fcc9aa0aa658ee27bb88dae unknown_commands=0
2026-12-02 13:04:49 UTC  DONE  all conditions hold
2026-12-02 13:24:15 UTC  DONE  all conditions hold
```
