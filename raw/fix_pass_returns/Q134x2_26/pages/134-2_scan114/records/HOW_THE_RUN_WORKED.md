# How the run worked: Q134x2_26_134-2_114

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_26_134-2_114

Page: cote 134-2, scan 114. Written by tools/done.py from out/progress.log, 2026-12-02 14:18:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 9 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| PLAIN | 1 |
| SENSE | 3 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:42:24 UTC  PLACES  places=12 pictures=8 his=0 placed_by_map=48
2026-12-02 13:44:39 UTC  CROP  P02 P02_c01.jpg scan_box=335,203,411,258 size=700x507
2026-12-02 13:44:40 UTC  CROP  P03 P03_c01.jpg scan_box=1014,197,1102,261 size=700x509
2026-12-02 13:44:40 UTC  CROP  P05 P05_c01.jpg scan_box=582,312,688,360 size=700x317
2026-12-02 13:44:41 UTC  CROP  P13 P13_c01.jpg scan_box=186,628,397,689 size=700x202
2026-12-02 13:44:41 UTC  CROP  P15 P15_c01.jpg scan_box=1514,681,1666,746 size=700x299 on=page.jpg
2026-12-02 13:44:41 UTC  CROP  P17 P17_c01.jpg scan_box=831,826,1031,904 size=700x273
2026-12-02 13:44:42 UTC  CROP  P17 P17_c02.jpg scan_box=1036,839,1232,906 size=700x239
2026-12-02 13:44:42 UTC  CROP  P29 P29_c01.jpg scan_box=274,1479,337,1538 size=700x656
2026-12-02 13:44:43 UTC  CROP  P30 P30_c01.jpg scan_box=547,1464,744,1532 size=700x242
2026-12-02 13:44:43 UTC  CROP  P31 P31_c01.jpg scan_box=1193,1522,1503,1590 size=700x154
2026-12-02 13:44:43 UTC  CROP  P33 P33_c01.jpg scan_box=794,1589,901,1643 size=700x353
2026-12-02 13:44:44 UTC  CROP  P47 P47_c01.jpg scan_box=893,2190,959,2244 size=700x573
2026-12-02 13:44:44 UTC  CROP  P49 P49_c01.jpg scan_box=51,303,203,554 size=424x700 on=page.jpg
2026-12-02 13:48:41 UTC  CROP  P49 P49_c02.jpg scan_box=118,406,175,477 size=562x700 on=G01
2026-12-02 13:49:46 UTC  READINGS  places=12 letters=12 seen_sha256=478fffc8cd5935acbd3de3a14c3aba76ea501d084adfaac22e909e8ecf00516b
2026-12-02 13:53:27 UTC  CROP  X01 X01_c01.jpg scan_box=619,2287,1054,2344 size=700x92 on=G08
2026-12-02 13:55:35 UTC  APPLY  places=12 changed=10 page_sha256=c657d598c06c9efcffd8bbe47e2b76a7aff9b7bfdfedb32e2666711a560551fd answers_sha256=3126fb9892b229fa0df794d51a7fc92a5037b4851d796883ba4aa3568a745687 unknown_commands=0
2026-12-02 13:55:35 UTC  DONE  all conditions hold
2026-12-02 14:18:53 UTC  DONE  all conditions hold
```
