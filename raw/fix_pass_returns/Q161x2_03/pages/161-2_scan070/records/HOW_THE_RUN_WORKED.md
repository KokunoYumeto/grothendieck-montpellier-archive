# How the run worked: Q161x2_03_161-2_070

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x2_03_161-2_070

Page: cote 161-2, scan 70. Written by tools/done.py from out/progress.log, 2026-12-02 08:50:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SKELETON | 5 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 16 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 17 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:39:28 UTC  PLACES  places=21 pictures=3 his=0 placed_by_map=20
2026-12-02 08:40:33 UTC  CROP  P02 P02_c01.jpg scan_box=201,314,368,381 size=700x281
2026-12-02 08:40:34 UTC  CROP  P03 P03_c01.jpg scan_box=427,308,561,376 size=700x355
2026-12-02 08:40:34 UTC  CROP  P05 P05_c01.jpg scan_box=305,461,542,518 size=700x168
2026-12-02 08:40:34 UTC  CROP  P06 P06_c01.jpg scan_box=276,514,327,582 size=525x700
2026-12-02 08:40:34 UTC  CROP  P07 P07_c01.jpg scan_box=325,529,502,587 size=700x229
2026-12-02 08:40:34 UTC  CROP  P08 P08_c01.jpg scan_box=514,528,775,583 size=700x148
2026-12-02 08:40:35 UTC  CROP  P09 P09_c01.jpg scan_box=1407,522,1696,593 size=700x172
2026-12-02 08:40:35 UTC  CROP  P10 P10_c01.jpg scan_box=215,599,393,648 size=700x193
2026-12-02 08:40:35 UTC  CROP  P12 P12_c01.jpg scan_box=1076,587,1282,654 size=700x228
2026-12-02 08:40:35 UTC  CROP  P13 P13_c01.jpg scan_box=738,722,934,786 size=700x229
2026-12-02 08:40:35 UTC  CROP  P14 P14_c01.jpg scan_box=1483,726,1591,775 size=700x318
2026-12-02 08:40:35 UTC  CROP  P15 P15_c01.jpg scan_box=264,802,329,863 size=700x657
2026-12-02 08:40:36 UTC  CROP  P16 P16_c01.jpg scan_box=467,862,590,926 size=700x364
2026-12-02 08:40:36 UTC  CROP  P17 P17_c01.jpg scan_box=1146,919,1304,990 size=700x315
2026-12-02 08:40:36 UTC  CROP  P18 P18_c01.jpg scan_box=1388,925,1496,994 size=700x447
2026-12-02 08:40:36 UTC  CROP  P19 P19_c01.jpg scan_box=225,1005,478,1075 size=700x194
2026-12-02 08:40:36 UTC  CROP  P20 P20_c01.jpg scan_box=1140,1004,1232,1065 size=700x464
2026-12-02 08:40:36 UTC  CROP  P21 P21_c01.jpg scan_box=17,530,202,671 size=700x534 on=G02
2026-12-02 08:40:37 UTC  CROP  P22 P22_c01.jpg scan_box=13,761,168,853 size=700x415 on=G03
2026-12-02 08:40:37 UTC  CROP  P22 P22_c02.jpg scan_box=19,868,181,964 size=700x415 on=G03
2026-12-02 08:42:05 UTC  CROP  X01 X01_c01.jpg scan_box=206,495,537,538 size=700x91 on=G02
2026-12-02 08:42:05 UTC  CROP  P21 P21_c02.jpg scan_box=17,601,201,672 size=700x270 on=G02
2026-12-02 08:42:05 UTC  CROP  P22 P22_c03.jpg scan_box=8,757,173,855 size=700x416 on=page.jpg
2026-12-02 08:42:56 UTC  READINGS  places=21 letters=42 seen_sha256=e278092ac50b40a75fb916fcf907d575797259d14bc1d2a7ea792d5e0326ba20
2026-12-02 08:47:41 UTC  APPLY  places=21 changed=3 page_sha256=07654164bc90675208eaebbbc1cdb87ba14a5526ced3dd8e80b6bd403b2023fd answers_sha256=8b97cbbb29bcbe289ee0c675f9aa2d2718dd6dcd121813b5168bfb76fdb3775f unknown_commands=0
2026-12-02 08:47:41 UTC  DONE  all conditions hold
2026-12-02 08:50:16 UTC  DONE  all conditions hold
```
