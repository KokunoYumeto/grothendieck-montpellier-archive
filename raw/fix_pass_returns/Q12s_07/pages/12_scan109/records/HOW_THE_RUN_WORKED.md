# How the run worked: Q12s_07_12_109

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q12s_07_12_109

Page: cote 12, scan 109. Written by tools/done.py from out/progress.log, 2026-12-02 16:25:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 4 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 5 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 16:03:31 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=17
2026-12-02 16:05:00 UTC  CROP  P01 P01_c01.jpg scan_box=828,235,1335,309 size=700x102
2026-12-02 16:05:00 UTC  CROP  P02 P02_c01.jpg scan_box=476,305,874,384 size=700x139
2026-12-02 16:05:01 UTC  CROP  P03 P03_c01.jpg scan_box=277,373,841,464 size=700x113
2026-12-02 16:05:01 UTC  CROP  P05 P05_c01.jpg scan_box=297,532,863,605 size=700x90
2026-12-02 16:05:02 UTC  CROP  P06 P06_c01.jpg scan_box=294,833,596,917 size=700x195
2026-12-02 16:05:02 UTC  CROP  P07 P07_c01.jpg scan_box=301,988,837,1040 size=700x68
2026-12-02 16:05:03 UTC  CROP  P08 P08_c01.jpg scan_box=919,1191,1487,1262 size=700x88
2026-12-02 16:05:03 UTC  CROP  P09 P09_c01.jpg scan_box=941,1237,1076,1315 size=700x404
2026-12-02 16:05:04 UTC  CROP  P11 P11_c01.jpg scan_box=952,1310,1360,1387 size=700x132
2026-12-02 16:05:04 UTC  CROP  P12 P12_c01.jpg scan_box=622,1512,837,1612 size=700x326
2026-12-02 16:05:05 UTC  CROP  P15 P15_c01.jpg scan_box=955,1852,1475,1934 size=700x110
2026-12-02 16:05:05 UTC  CROP  P16 P16_c01.jpg scan_box=375,1955,599,2042 size=700x272
2026-12-02 16:05:06 UTC  CROP  P17 P17_c01.jpg scan_box=1013,1955,1462,2025 size=700x109
2026-12-02 16:05:06 UTC  CROP  P19 P19_c01.jpg scan_box=56,0,186,72 size=700x388 on=page.jpg
2026-12-02 16:22:03 UTC  CROP  P15 P15_c02.jpg scan_box=1023,1837,1488,1901 size=700x96
2026-12-02 16:22:03 UTC  CROP  X01 X01_c01.jpg scan_box=1125,1474,1388,1541 size=700x178 on=G04
2026-12-02 16:22:34 UTC  READINGS  places=14 letters=16 seen_sha256=531c24aaade52897bb72fce52943f0c2d2d421931304fc909b173341f8e8cf2e
2026-12-02 16:22:43 UTC  CROP  X02 X02_c01.jpg scan_box=1156,1705,1259,1781 size=700x517 on=G04
2026-12-02 16:23:58 UTC  APPLY-STOPPED  out/extra.tsv, row 1: that stretch lies inside a place of out/places.tsv; decide it in its row there.
2026-12-02 16:24:05 UTC  APPLY-STOPPED  out/extra.tsv, row 1: the text under `before` stands 2 times in sealed/base.tex; give a stretch that stands there once, copied exactly (a word or two beside it as they stand, in both columns).
2026-12-02 16:24:23 UTC  APPLY-STOPPED  out/extra.tsv, row 1: the text under `before` stands 0 times in sealed/base.tex; give a stretch that stands there once, copied exactly (a word or two beside it as they stand, in both columns).
2026-12-02 16:24:37 UTC  APPLY  places=14 changed=9 page_sha256=302cfa4287ecf8e95e64bbd991a1b10e74c50b0eeff8a520b59d29f76f2c8cd5 answers_sha256=4dd349db2bef1d2e3f5e206bd608f6eb493132eaa45f1ef3774bc34a9b891056 unknown_commands=0
2026-12-02 16:24:37 UTC  DONE  all conditions hold
2026-12-02 16:25:02 UTC  DONE  all conditions hold
```
