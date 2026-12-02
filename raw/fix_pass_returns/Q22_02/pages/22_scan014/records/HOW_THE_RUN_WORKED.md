# How the run worked: Q22_02_22_014

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q22_02_22_014

Page: cote 22, scan 14. Written by tools/done.py from out/progress.log, 2026-12-02 12:09:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 3 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 4 |
| SKELETON | 3 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 2 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:50:30 UTC  PLACES  places=8 pictures=7 his=0 placed_by_map=18
2026-12-02 11:51:48 UTC  CROP  P06 P06_c01.jpg scan_box=1155,605,1515,692 size=700x169
2026-12-02 11:51:48 UTC  CROP  P07 P07_c01.jpg scan_box=528,844,587,918 size=558x700
2026-12-02 11:51:48 UTC  CROP  P10 P10_c01.jpg scan_box=774,1069,1208,1128 size=700x95
2026-12-02 11:51:48 UTC  CROP  P14 P14_c01.jpg scan_box=931,1385,1110,1453 size=700x266
2026-12-02 11:51:48 UTC  CROP  P15 P15_c01.jpg scan_box=210,1586,513,1643 size=700x132
2026-12-02 11:51:49 UTC  CROP  P15 P15_c02.jpg scan_box=1112,1637,1555,1711 size=700x117
2026-12-02 11:51:49 UTC  CROP  P15 P15_c03.jpg scan_box=730,1718,842,1790 size=700x450
2026-12-02 11:51:49 UTC  CROP  P16 P16_c01.jpg scan_box=413,1935,464,1997 size=576x700
2026-12-02 11:51:49 UTC  CROP  X01 X01_c01.jpg scan_box=174,150,329,286 size=700x614 on=page.jpg
2026-12-02 11:53:05 UTC  READINGS  places=8 letters=16 seen_sha256=cfc8674f47259acdeb41beea20a55f45604583a626a70eccc9f3ea0db65d61f6
2026-12-02 11:55:13 UTC  APPLY  places=8 changed=4 page_sha256=893b858524f212520733986070489d160384c285aa9174a75043ac57799d0a1a answers_sha256=503521b2967fb4593391ed633cb349f511f4fa5944b321c24d3e17afaf9f018e unknown_commands=0
2026-12-02 11:55:13 UTC  DONE  all conditions hold
2026-12-02 12:09:31 UTC  DONE  all conditions hold
```
