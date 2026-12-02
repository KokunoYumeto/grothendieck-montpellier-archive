# How the run worked: P84_03_84_018

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P84_03_84_018

Page: cote 84, scan 18. Written by tools/done.py from out/progress.log, 2026-12-02 08:43:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 3 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 8 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:18:15 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=18
2026-12-02 08:19:20 UTC  CROP  P01 P01_c01.jpg scan_box=579,85,919,191 size=700x218
2026-12-02 08:19:20 UTC  CROP  P02 P02_c01.jpg scan_box=728,233,877,337 size=700x489
2026-12-02 08:19:21 UTC  CROP  P02 P02_c02.jpg scan_box=1237,209,1638,342 size=700x232
2026-12-02 08:19:21 UTC  CROP  P03 P03_c01.jpg scan_box=240,361,370,455 size=700x506
2026-12-02 08:19:21 UTC  CROP  P04 P04_c01.jpg scan_box=195,465,445,577 size=700x314
2026-12-02 08:19:21 UTC  CROP  P07 P07_c01.jpg scan_box=211,790,363,846 size=700x258
2026-12-02 08:19:21 UTC  CROP  P08 P08_c01.jpg scan_box=1218,739,1415,816 size=700x274
2026-12-02 08:19:22 UTC  CROP  P09 P09_c01.jpg scan_box=138,867,392,973 size=700x292
2026-12-02 08:19:22 UTC  CROP  P10 P10_c01.jpg scan_box=618,957,801,1053 size=700x367
2026-12-02 08:19:22 UTC  CROP  P10 P10_c02.jpg scan_box=1112,913,1399,1018 size=700x256
2026-12-02 08:19:22 UTC  CROP  P11 P11_c01.jpg scan_box=459,1337,840,1432 size=700x175
2026-12-02 08:19:22 UTC  CROP  P11 P11_c02.jpg scan_box=1117,1311,1322,1413 size=700x348
2026-12-02 08:19:22 UTC  CROP  P11 P11_c03.jpg scan_box=543,1111,943,1275 size=700x287 on=page.jpg
2026-12-02 08:19:23 UTC  CROP  P12 P12_c01.jpg scan_box=221,1490,339,1590 size=700x593
2026-12-02 08:19:23 UTC  CROP  P13 P13_c01.jpg scan_box=1243,1445,1664,1582 size=700x228
2026-12-02 08:19:23 UTC  CROP  P14 P14_c01.jpg scan_box=569,1639,1160,1749 size=700x130
2026-12-02 08:19:23 UTC  CROP  P16 P16_c01.jpg scan_box=492,1879,928,2015 size=700x218
2026-12-02 08:20:37 UTC  READINGS  places=13 letters=23 seen_sha256=6ff086e0cc3479ebc9c23f8aa21829d9a9f3597fb4fe89a44ffd21115857c671
2026-12-02 08:21:40 UTC  CROP  P14 P14_c02.jpg scan_box=709,1648,788,1724 size=700x673
2026-12-02 08:22:43 UTC  APPLY  places=13 changed=5 page_sha256=121fdfcaad0e602a03a50710560d20a109d8fd5e480bda1782996b4d712adbe4 answers_sha256=1aa34e67950692a1fc40014674ca682500dd83854c82f32c094c83a4ab823bda unknown_commands=0
2026-12-02 08:22:43 UTC  DONE  all conditions hold
2026-12-02 08:38:59 UTC  DONE  all conditions hold
2026-12-02 08:41:44 UTC  DONE  all conditions hold
2026-12-02 08:43:26 UTC  DONE  all conditions hold
```
