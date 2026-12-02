# How the run worked: Q87_01_87_006

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q87_01_87_006

Page: cote 87, scan 6. Written by tools/done.py from out/progress.log, 2026-12-02 12:55:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 9 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 6 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:36:52 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=20
2026-12-02 12:38:23 UTC  CROP  P01 P01_c01.jpg scan_box=687,61,845,148 size=700x385
2026-12-02 12:38:23 UTC  CROP  P02 P02_c01.jpg scan_box=1134,280,1246,339 size=700x369
2026-12-02 12:38:23 UTC  CROP  P05 P05_c01.jpg scan_box=249,793,524,893 size=700x255
2026-12-02 12:38:24 UTC  CROP  P09 P09_c01.jpg scan_box=1249,1026,1409,1128 size=700x446
2026-12-02 12:38:24 UTC  CROP  P10 P10_c01.jpg scan_box=581,1294,956,1414 size=700x224
2026-12-02 12:38:24 UTC  CROP  P10 P10_c02.jpg scan_box=991,1297,1282,1397 size=700x241
2026-12-02 12:38:24 UTC  CROP  P10 P10_c03.jpg scan_box=1315,1422,1658,1545 size=700x251
2026-12-02 12:38:25 UTC  CROP  P11 P11_c01.jpg scan_box=443,1584,542,1648 size=700x453
2026-12-02 12:38:25 UTC  CROP  P14 P14_c01.jpg scan_box=674,1708,842,1802 size=700x392
2026-12-02 12:38:25 UTC  CROP  P15 P15_c01.jpg scan_box=855,1740,1011,1799 size=700x265
2026-12-02 12:38:25 UTC  CROP  P17 P17_c01.jpg scan_box=729,1988,858,2068 size=700x434
2026-12-02 12:38:25 UTC  CROP  P17 P17_c02.jpg scan_box=862,1968,973,2042 size=700x467
2026-12-02 12:38:26 UTC  CROP  P18 P18_c01.jpg scan_box=1103,1961,1429,2074 size=700x243
2026-12-02 12:38:26 UTC  CROP  P19 P19_c01.jpg scan_box=907,2096,1059,2158 size=700x286
2026-12-02 12:38:26 UTC  CROP  P20 P20_c01.jpg scan_box=744,2269,948,2339 size=700x240
2026-12-02 12:40:35 UTC  READINGS  places=13 letters=24 seen_sha256=eb1adb74fe9810e28b455983e47f46de045a43f94780e6542e66244e33531e32
2026-12-02 12:42:50 UTC  APPLY  places=13 changed=6 page_sha256=ae491ffef3ca4a7fb50189e6cf922315528d6fd8d8f714434cd3d7010ca2a9eb answers_sha256=bed6b2e8e01423b9f43d1e0e21734125228aa60b3b4da17534857c9d6ba50ecd unknown_commands=0
2026-12-02 12:42:50 UTC  DONE  all conditions hold
2026-12-02 12:55:46 UTC  DONE  all conditions hold
```
