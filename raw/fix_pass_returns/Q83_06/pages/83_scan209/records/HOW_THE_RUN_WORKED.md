# How the run worked: Q83_06_83_209

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q83_06_83_209

Page: cote 83, scan 209. Written by tools/done.py from out/progress.log, 2026-12-02 12:55:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 2 |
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
| INK | 3 |
| PAGE | 7 |
| SENSE | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:40:09 UTC  PLACES  places=12 pictures=2 his=0 placed_by_map=2
2026-12-02 12:41:05 UTC  CROP  P03 P03_c01.jpg scan_box=136,124,612,556 size=700x635 on=page.jpg
2026-12-02 12:41:06 UTC  CROP  P03 P03_c02.jpg scan_box=388,280,464,408 size=416x700 on=page.jpg
2026-12-02 12:41:06 UTC  CROP  P08 P08_c01.jpg scan_box=328,340,420,408 size=700x517 on=page.jpg
2026-12-02 12:41:06 UTC  CROP  P09 P09_c01.jpg scan_box=858,929,1069,1010 size=700x269
2026-12-02 12:41:06 UTC  CROP  P10 P10_c01.jpg scan_box=547,1215,711,1293 size=700x333
2026-12-02 12:41:07 UTC  CROP  P11 P11_c01.jpg scan_box=660,1194,778,1299 size=700x623
2026-12-02 12:41:07 UTC  CROP  P12 P12_c01.jpg scan_box=1367,977,1906,1106 size=700x168
2026-12-02 12:41:07 UTC  CROP  P12 P12_c02.jpg scan_box=1388,1190,1640,1342 size=700x422
2026-12-02 12:41:07 UTC  CROP  P13 P13_c01.jpg scan_box=1351,1553,1566,1663 size=700x358
2026-12-02 12:42:30 UTC  CROP  P12 P12_c03.jpg scan_box=1653,997,1831,1081 size=700x330
2026-12-02 12:42:30 UTC  CROP  P09 P09_c02.jpg scan_box=1331,726,1552,813 size=700x276
2026-12-02 12:42:30 UTC  CROP  P13 P13_c02.jpg scan_box=1436,1568,1573,1676 size=700x552
2026-12-02 12:43:34 UTC  READINGS  places=12 letters=22 seen_sha256=b61403d3f53659beb02ede6ca60922b1d8cd4a6dea56a8ef47064aa4e3eac27e
2026-12-02 12:44:50 UTC  CROP  X01 X01_c01.jpg scan_box=670,1226,722,1286 size=607x700 on=G01
2026-12-02 12:44:50 UTC  CROP  X02 X02_c01.jpg scan_box=803,737,914,806 size=700x435 on=G01
2026-12-02 12:46:28 UTC  APPLY  places=12 changed=5 page_sha256=2d79864cafd1c3d4f8553473022ae37f012aadf0fba0c5bb95530ab09f6dd6b5 answers_sha256=175339fbe3a259300671ecc87998abbbe88f7c358ccc6058acd012177d925e7a unknown_commands=0
2026-12-02 12:46:28 UTC  DONE  all conditions hold
2026-12-02 12:52:50 UTC  DONE  all conditions hold
2026-12-02 12:55:26 UTC  DONE  all conditions hold
```
