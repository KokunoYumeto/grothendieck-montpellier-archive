# How the run worked: Q149s_06_149_093

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q149s_06_149_093

Page: cote 149, scan 93. Written by tools/done.py from out/progress.log, 2026-12-02 16:30:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 5 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 5 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 16:01:49 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=26
2026-12-02 16:03:16 UTC  CROP  P01 P01_c01.jpg scan_box=516,88,661,166 size=700x377
2026-12-02 16:03:17 UTC  CROP  P02 P02_c01.jpg scan_box=609,33,1050,172 size=700x221
2026-12-02 16:03:17 UTC  CROP  P03 P03_c01.jpg scan_box=1078,51,1174,155 size=646x700
2026-12-02 16:03:17 UTC  CROP  P04 P04_c01.jpg scan_box=1172,135,1345,248 size=700x457
2026-12-02 16:03:17 UTC  CROP  P07 P07_c01.jpg scan_box=871,250,1545,353 size=700x107
2026-12-02 16:03:17 UTC  CROP  P13 P13_c01.jpg scan_box=1222,671,1479,740 size=700x188
2026-12-02 16:03:17 UTC  CROP  P14 P14_c01.jpg scan_box=637,875,775,989 size=700x578
2026-12-02 16:03:18 UTC  CROP  P19 P19_c01.jpg scan_box=355,1232,540,1350 size=700x446
2026-12-02 16:03:18 UTC  CROP  P23 P23_c01.jpg scan_box=732,1484,968,1589 size=700x311
2026-12-02 16:03:18 UTC  CROP  P25 P25_c01.jpg scan_box=346,2101,533,2195 size=700x352
2026-12-02 16:03:18 UTC  CROP  P02 P02_c02.jpg scan_box=663,37,763,112 size=700x525
2026-12-02 16:03:18 UTC  CROP  X01 X01_c01.jpg scan_box=1043,607,1550,691 size=700x116 on=G02
2026-12-02 16:04:47 UTC  READINGS  places=11 letters=15 seen_sha256=bbd586b9096536a2363b429a47f95d4ffb2f592b0d44085383810e6b4d51c1d9
2026-12-02 16:22:38 UTC  CROP  P07 P07_c02.jpg scan_box=1244,251,1506,330 size=700x211
2026-12-02 16:22:38 UTC  CROP  P13 P13_c02.jpg scan_box=793,688,1160,841 size=700x292
2026-12-02 16:25:00 UTC  APPLY  places=11 changed=6 page_sha256=bfb0a5f904747838e875511ebab890daff5fabbad56a5b1ec0478bc93e34384b answers_sha256=3de6f5c8ea72f3d5d10165f040006033457cc0b92c52d43e9387499558a50c98 unknown_commands=0
2026-12-02 16:25:01 UTC  DONE  all conditions hold
2026-12-02 16:30:00 UTC  DONE  all conditions hold
```
