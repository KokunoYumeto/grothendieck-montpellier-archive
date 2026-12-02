# How the run worked: Q98_06_98_039

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q98_06_98_039

Page: cote 98, scan 39. Written by tools/done.py from out/progress.log, 2026-12-02 12:07:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 3 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:36:17 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=15
2026-12-02 11:37:21 UTC  CROP  P01 P01_c01.jpg scan_box=548,67,643,146 size=700x582
2026-12-02 11:37:21 UTC  CROP  P05 P05_c01.jpg scan_box=251,448,573,543 size=700x207
2026-12-02 11:37:21 UTC  CROP  P06 P06_c01.jpg scan_box=626,463,856,552 size=700x271
2026-12-02 11:37:21 UTC  CROP  P06 P06_c02.jpg scan_box=904,462,1172,560 size=700x256
2026-12-02 11:37:21 UTC  CROP  P06 P06_c03.jpg scan_box=1209,472,1448,568 size=700x281
2026-12-02 11:37:22 UTC  CROP  P06 P06_c04.jpg scan_box=1454,478,1646,581 size=700x376
2026-12-02 11:37:22 UTC  CROP  P08 P08_c01.jpg scan_box=547,754,912,879 size=700x240
2026-12-02 11:37:22 UTC  CROP  P08 P08_c02.jpg scan_box=1182,758,1651,891 size=700x199
2026-12-02 11:37:22 UTC  CROP  P10 P10_c01.jpg scan_box=1166,1209,1624,1301 size=700x141
2026-12-02 11:37:22 UTC  CROP  P12 P12_c01.jpg scan_box=566,1328,695,1447 size=700x646
2026-12-02 11:37:22 UTC  CROP  P13 P13_c01.jpg scan_box=484,1435,844,1535 size=700x194
2026-12-02 11:37:23 UTC  CROP  P14 P14_c01.jpg scan_box=1375,1547,1544,1622 size=700x311
2026-12-02 11:37:23 UTC  CROP  P15 P15_c01.jpg scan_box=593,1733,945,1836 size=700x205
2026-12-02 11:37:23 UTC  CROP  P15 P15_c02.jpg scan_box=933,1721,1247,1837 size=700x259
2026-12-02 11:37:23 UTC  CROP  P15 P15_c03.jpg scan_box=1242,1725,1609,1842 size=700x223
2026-12-02 11:37:23 UTC  CROP  P18 P18_c01.jpg scan_box=54,1363,281,1538 size=700x540 on=G03
2026-12-02 11:39:25 UTC  READINGS  places=11 letters=20 seen_sha256=b2f636b908851f9f584d4adbed130308a2c998b6465d0039a72b9fd186bf6b2a
2026-12-02 11:40:55 UTC  CROP  P18 P18_c02.jpg scan_box=204,1365,275,1425 size=700x592 on=G03
2026-12-02 11:43:04 UTC  APPLY  places=11 changed=7 page_sha256=bad75bbf0ee9dbc79093657e274e9ecf4ad9aa85041ad64debc527ee15e28437 answers_sha256=22e3b167dcb38244b7c55ebde7de4ef9f82e245864352d0de434335dd36df694 unknown_commands=0
2026-12-02 11:43:04 UTC  DONE  all conditions hold
2026-12-02 12:07:50 UTC  DONE  all conditions hold
```
