# How the run worked: Q85_08_85_044

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q85_08_85_044

Page: cote 85, scan 44. Written by tools/done.py from out/progress.log, 2026-12-02 12:18:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 9 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 15 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 7 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:52:59 UTC  PLACES  places=20 pictures=6 his=0 placed_by_map=27
2026-12-02 11:55:03 UTC  CROP  P01 P01_c01.jpg scan_box=736,53,833,122 size=700x498
2026-12-02 11:55:03 UTC  CROP  P02 P02_c01.jpg scan_box=838,54,1033,152 size=700x352
2026-12-02 11:55:03 UTC  CROP  P03 P03_c01.jpg scan_box=1460,33,1660,160 size=700x444
2026-12-02 11:55:03 UTC  CROP  P04 P04_c01.jpg scan_box=200,149,294,229 size=700x596
2026-12-02 11:55:04 UTC  CROP  P05 P05_c01.jpg scan_box=568,155,759,241 size=700x315
2026-12-02 11:55:04 UTC  CROP  P06 P06_c01.jpg scan_box=1346,167,1431,247 size=700x659
2026-12-02 11:55:04 UTC  CROP  P07 P07_c01.jpg scan_box=1503,181,1602,259 size=700x552
2026-12-02 11:55:05 UTC  CROP  P08 P08_c01.jpg scan_box=639,319,854,404 size=700x277
2026-12-02 11:55:05 UTC  CROP  P09 P09_c01.jpg scan_box=573,410,928,492 size=700x162
2026-12-02 11:55:05 UTC  CROP  P10 P10_c01.jpg scan_box=1089,410,1357,503 size=700x243
2026-12-02 11:55:05 UTC  CROP  P13 P13_c01.jpg scan_box=739,652,989,746 size=700x263
2026-12-02 11:55:05 UTC  CROP  P13 P13_c02.jpg scan_box=395,735,699,902 size=700x385
2026-12-02 11:55:06 UTC  CROP  P14 P14_c01.jpg scan_box=690,903,993,999 size=700x222
2026-12-02 11:55:06 UTC  CROP  P14 P14_c02.jpg scan_box=1069,1175,1390,1290 size=700x251
2026-12-02 11:55:06 UTC  CROP  P14 P14_c03.jpg scan_box=1232,1277,1520,1381 size=700x253
2026-12-02 11:55:06 UTC  CROP  P16 P16_c01.jpg scan_box=1353,1459,1642,1554 size=700x230
2026-12-02 11:55:06 UTC  CROP  P17 P17_c01.jpg scan_box=330,1558,423,1611 size=700x399
2026-12-02 11:55:06 UTC  CROP  P18 P18_c01.jpg scan_box=670,1607,917,1683 size=700x215
2026-12-02 11:55:07 UTC  CROP  P20 P20_c01.jpg scan_box=1325,1577,1601,1675 size=700x249
2026-12-02 11:55:07 UTC  CROP  P21 P21_c01.jpg scan_box=331,1764,676,1851 size=700x177
2026-12-02 11:55:07 UTC  CROP  P24 P24_c01.jpg scan_box=1419,1808,1679,1964 size=700x420 on=page.jpg
2026-12-02 11:55:07 UTC  CROP  P27 P27_c01.jpg scan_box=637,2269,1072,2337 size=700x109
2026-12-02 11:56:53 UTC  READINGS  places=20 letters=36 seen_sha256=561b14fd5869833013bbca00c016b554840e2b9611df4da0312073584cbfb460
2026-12-02 11:59:48 UTC  CROP  P14 P14_c04.jpg scan_box=930,1004,1043,1068 size=700x396
2026-12-02 11:59:48 UTC  CROP  P14 P14_c05.jpg scan_box=1223,1060,1378,1126 size=700x298
2026-12-02 11:59:48 UTC  CROP  X02 X02_c01.jpg scan_box=1338,496,1444,572 size=700x502 on=G02
2026-12-02 12:01:44 UTC  APPLY-STOPPED  out/extra.tsv, row 1: the text under `before` stands 1 times in sealed/base.tex; give a stretch that stands there once, copied exactly (a word or two beside it as they stand, in both columns).
2026-12-02 12:02:00 UTC  APPLY  places=20 changed=14 page_sha256=6811b4acba8b1750b3dc4caafb43d355a496005012eb1b21f0ab9acae9babe77 answers_sha256=bcdbce3b679c14af7030ddf6eff06a100d10d11c872f699026877c0eda6f7839 unknown_commands=0
2026-12-02 12:02:00 UTC  DONE  all conditions hold
2026-12-02 12:18:08 UTC  DONE  all conditions hold
```
