# How the run worked: Q42_01_42_006

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q42_01_42_006

Page: cote 42, scan 6. Written by tools/done.py from out/progress.log, 2026-12-02 12:01:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 8 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 7 |
| SKELETON | 4 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 15 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 11 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:52:07 UTC  PLACES  places=23 pictures=5 his=0 placed_by_map=28
2026-12-02 11:53:33 UTC  CROP  P01 P01_c01.jpg scan_box=215,59,444,220 size=700x492
2026-12-02 11:53:33 UTC  CROP  P02 P02_c01.jpg scan_box=642,233,829,314 size=700x303
2026-12-02 11:53:33 UTC  CROP  P03 P03_c01.jpg scan_box=932,230,1068,311 size=700x417
2026-12-02 11:53:33 UTC  CROP  P04 P04_c01.jpg scan_box=1133,230,1381,324 size=700x265
2026-12-02 11:53:33 UTC  CROP  P06 P06_c01.jpg scan_box=928,343,1112,416 size=700x278
2026-12-02 11:53:34 UTC  CROP  P08 P08_c01.jpg scan_box=294,421,485,496 size=700x275
2026-12-02 11:53:34 UTC  CROP  P10 P10_c01.jpg scan_box=1292,503,1488,584 size=700x289
2026-12-02 11:53:34 UTC  CROP  P11 P11_c01.jpg scan_box=301,607,537,674 size=700x199
2026-12-02 11:53:34 UTC  CROP  P12 P12_c01.jpg scan_box=1362,589,1470,676 size=700x564
2026-12-02 11:53:34 UTC  CROP  P13 P13_c01.jpg scan_box=309,667,1177,770 size=700x83
2026-12-02 11:53:35 UTC  CROP  P14 P14_c01.jpg scan_box=1108,773,1218,834 size=700x388
2026-12-02 11:53:35 UTC  CROP  P16 P16_c01.jpg scan_box=1026,911,1190,978 size=700x286
2026-12-02 11:53:35 UTC  CROP  P17 P17_c01.jpg scan_box=336,1010,569,1073 size=700x189
2026-12-02 11:53:35 UTC  CROP  P18 P18_c01.jpg scan_box=793,1007,930,1085 size=700x399
2026-12-02 11:53:36 UTC  CROP  P19 P19_c01.jpg scan_box=1265,1009,1421,1083 size=700x332
2026-12-02 11:53:36 UTC  CROP  P20 P20_c01.jpg scan_box=506,1115,704,1171 size=700x198
2026-12-02 11:53:36 UTC  CROP  P21 P21_c01.jpg scan_box=1428,1389,1605,1466 size=700x305
2026-12-02 11:53:36 UTC  CROP  P22 P22_c01.jpg scan_box=370,1479,576,1565 size=700x292
2026-12-02 11:53:36 UTC  CROP  P23 P23_c01.jpg scan_box=730,1902,1314,1970 size=700x82
2026-12-02 11:53:37 UTC  CROP  P24 P24_c01.jpg scan_box=1050,1952,1128,2008 size=700x503
2026-12-02 11:53:37 UTC  CROP  P26 P26_c01.jpg scan_box=1536,2027,1627,2079 size=700x400
2026-12-02 11:53:37 UTC  CROP  P27 P27_c01.jpg scan_box=635,2076,719,2135 size=700x492
2026-12-02 11:54:56 UTC  CROP  P13 P13_c02.jpg scan_box=640,655,1123,716 size=700x88
2026-12-02 11:54:56 UTC  CROP  P23 P23_c02.jpg scan_box=1253,1902,1560,1964 size=700x141
2026-12-02 11:55:50 UTC  READINGS  places=23 letters=45 seen_sha256=7c66182f167ca2104b476f1ed487d59e1eeb027de727900281a180eef93130a0
2026-12-02 11:58:21 UTC  CROP  P11 P11_c02.jpg scan_box=535,599,644,666 size=700x430
2026-12-02 12:00:28 UTC  APPLY  places=23 changed=11 page_sha256=8a4b8aa0e7cf9b385ea4548aefff8166bb11b4c1cd170e34a655ee415a28eb57 answers_sha256=7804509401be668bbb4f64d66cecd2a7b8e402d3193be4638d5770b8877af68c unknown_commands=0
2026-12-02 12:00:28 UTC  DONE  all conditions hold
2026-12-02 12:01:46 UTC  DONE  all conditions hold
```
