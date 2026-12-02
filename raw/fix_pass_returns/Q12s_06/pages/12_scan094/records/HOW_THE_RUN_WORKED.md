# How the run worked: Q12s_06_12_094

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q12s_06_12_094

Page: cote 12, scan 94. Written by tools/done.py from out/progress.log, 2026-12-02 16:27:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 1 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 3 |
| open | 8 |

| decided by | places |
|---|---|
| HIS | 1 |
| INK | 5 |
| PAGE | 2 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 4 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 16:01:01 UTC  PLACES  places=14 pictures=5 his=1 placed_by_map=24
2026-12-02 16:02:33 UTC  CROP  P02 P02_c01.jpg scan_box=263,268,561,355 size=700x204
2026-12-02 16:02:33 UTC  CROP  P04 P04_c01.jpg scan_box=651,202,1032,292 size=700x165
2026-12-02 16:02:33 UTC  CROP  P06 P06_c01.jpg scan_box=1028,341,1256,455 size=700x350
2026-12-02 16:02:33 UTC  CROP  P06 P06_c02.jpg scan_box=1294,346,1594,449 size=700x240
2026-12-02 16:02:33 UTC  CROP  P07 P07_c01.jpg scan_box=219,464,370,559 size=700x440
2026-12-02 16:02:33 UTC  CROP  P08 P08_c01.jpg scan_box=257,514,496,590 size=700x223 on=G02
2026-12-02 16:02:34 UTC  CROP  P09 P09_c01.jpg scan_box=1310,462,1473,562 size=700x429
2026-12-02 16:02:34 UTC  CROP  P11 P11_c01.jpg scan_box=422,675,776,775 size=700x198
2026-12-02 16:02:34 UTC  CROP  P12 P12_c01.jpg scan_box=1204,663,1513,754 size=700x206
2026-12-02 16:02:34 UTC  CROP  P17 P17_c01.jpg scan_box=1238,1135,1495,1243 size=700x294
2026-12-02 16:02:34 UTC  CROP  P20 P20_c01.jpg scan_box=989,1519,1353,1632 size=700x217
2026-12-02 16:02:34 UTC  CROP  P21 P21_c01.jpg scan_box=293,2010,521,2110 size=700x307
2026-12-02 16:02:35 UTC  CROP  P23 P23_c01.jpg scan_box=934,1982,1200,2082 size=700x263
2026-12-02 16:02:35 UTC  CROP  P24 P24_c01.jpg scan_box=1285,2048,1551,2124 size=700x200
2026-12-02 16:02:35 UTC  CROP  P25 P25_c01.jpg scan_box=11,354,328,1200 size=262x700 on=page.jpg
2026-12-02 16:02:35 UTC  CROP  X01 X01_c01.jpg scan_box=575,170,668,226 size=700x422 on=G01
2026-12-02 16:03:06 UTC  CROP  P25 P25_c02.jpg scan_box=7,799,263,1249 size=398x700 on=page.jpg
2026-12-02 16:04:42 UTC  READINGS  places=14 letters=18 seen_sha256=6b452ff2dd7b06184c25f255ff39c4fd2e917db1ac8954a39974afbf7420c279
2026-12-02 16:27:12 UTC  APPLY  places=14 changed=6 page_sha256=cbdf97e28e79426c846180fec29244fb2f3cdad065cb9e19d7f16863d6c2819b answers_sha256=62352b9bfc1dc1e7543b516070c5eaff476f9932ab2828bd7e39ae7e596cc07d unknown_commands=0
2026-12-02 16:27:12 UTC  DONE  all conditions hold
2026-12-02 16:27:45 UTC  DONE  all conditions hold
```
