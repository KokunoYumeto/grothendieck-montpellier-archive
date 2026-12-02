# How the run worked: Q11_32_11_040

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q11_32_11_040

Page: cote 11, scan 40. Written by tools/done.py from out/progress.log, 2026-12-02 09:03:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 12 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 4 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:44:13 UTC  PLACES  places=17 pictures=3 his=0 placed_by_map=32
2026-12-02 08:45:19 UTC  CROP  P02 P02_c01.jpg scan_box=1251,69,1689,177 size=700x173
2026-12-02 08:45:19 UTC  CROP  P03 P03_c01.jpg scan_box=210,213,288,293 size=682x700
2026-12-02 08:45:20 UTC  CROP  P06 P06_c01.jpg scan_box=278,302,479,371 size=700x240 on=G01
2026-12-02 08:45:20 UTC  CROP  P10 P10_c01.jpg scan_box=905,337,1180,403 size=700x168
2026-12-02 08:45:20 UTC  CROP  P12 P12_c01.jpg scan_box=304,396,1124,465 size=700x59
2026-12-02 08:45:20 UTC  CROP  P12 P12_c02.jpg scan_box=1123,354,1720,450 size=700x113
2026-12-02 08:45:20 UTC  CROP  P13 P13_c01.jpg scan_box=214,472,295,548 size=700x657
2026-12-02 08:45:20 UTC  CROP  P14 P14_c01.jpg scan_box=378,468,659,525 size=700x142
2026-12-02 08:45:20 UTC  CROP  P16 P16_c01.jpg scan_box=535,488,885,558 size=700x140
2026-12-02 08:45:21 UTC  CROP  P19 P19_c01.jpg scan_box=1064,576,1326,660 size=700x224
2026-12-02 08:45:21 UTC  CROP  P22 P22_c01.jpg scan_box=1553,702,1668,760 size=700x353
2026-12-02 08:45:21 UTC  CROP  P23 P23_c01.jpg scan_box=1497,742,1667,832 size=700x371
2026-12-02 08:45:21 UTC  CROP  P24 P24_c01.jpg scan_box=458,865,537,942 size=700x682
2026-12-02 08:45:21 UTC  CROP  P26 P26_c01.jpg scan_box=1494,838,1644,907 size=700x322
2026-12-02 08:45:21 UTC  CROP  P27 P27_c01.jpg scan_box=322,1089,520,1167 size=700x276
2026-12-02 08:45:22 UTC  CROP  P28 P28_c01.jpg scan_box=571,1076,983,1166 size=700x153
2026-12-02 08:45:22 UTC  CROP  P32 P32_c01.jpg scan_box=919,1320,990,1378 size=700x572
2026-12-02 08:46:04 UTC  CROP  P12 P12_c03.jpg scan_box=381,442,1188,485 size=700x37
2026-12-02 08:46:04 UTC  CROP  P26 P26_c02.jpg scan_box=253,948,934,1039 size=700x94
2026-12-02 08:46:34 UTC  READINGS  places=17 letters=32 seen_sha256=a6e69fe6e9e63b6aae69f5b1bdbd74cb3275c2853f88665c55c45fbf715e13dc
2026-12-02 08:47:41 UTC  CROP  P12 P12_c04.jpg scan_box=918,434,1170,484 size=700x139
2026-12-02 08:47:41 UTC  CROP  P07 P07_c01.jpg scan_box=811,285,1135,354 size=700x149 on=G01
2026-12-02 08:48:59 UTC  APPLY  places=17 changed=11 page_sha256=7500150920f8b219c52805e3a2d00aaec548ecc1d866421a363c1c71572fd30e answers_sha256=fa391d0d8dc6bcd2fab93d3090b765c0aeeb6a7b89c72311ee6603c3e73f480a unknown_commands=0
2026-12-02 08:48:59 UTC  DONE  all conditions hold
2026-12-02 09:03:30 UTC  DONE  all conditions hold
```
