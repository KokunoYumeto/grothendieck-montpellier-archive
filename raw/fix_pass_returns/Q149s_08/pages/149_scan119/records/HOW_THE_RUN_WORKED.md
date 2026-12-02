# How the run worked: Q149s_08_149_119

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q149s_08_149_119

Page: cote 149, scan 119. Written by tools/done.py from out/progress.log, 2026-12-02 15:58:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 3 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 5 |
| low | 5 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 8 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:51:11 UTC  PLACES  places=15 pictures=5 his=0 placed_by_map=26
2026-12-02 15:53:02 UTC  CROP  P01 P01_c01.jpg scan_box=1184,28,1462,146 size=700x297
2026-12-02 15:53:02 UTC  CROP  P02 P02_c01.jpg scan_box=602,138,687,252 size=522x700
2026-12-02 15:53:02 UTC  CROP  P04 P04_c01.jpg scan_box=1234,163,1486,234 size=700x197
2026-12-02 15:53:02 UTC  CROP  P06 P06_c01.jpg scan_box=341,419,508,498 size=700x331
2026-12-02 15:53:02 UTC  CROP  P07 P07_c01.jpg scan_box=1321,364,1664,495 size=700x267
2026-12-02 15:53:03 UTC  CROP  P08 P08_c01.jpg scan_box=484,515,576,615 size=644x700
2026-12-02 15:53:03 UTC  CROP  P10 P10_c01.jpg scan_box=759,553,1346,701 size=700x176
2026-12-02 15:53:03 UTC  CROP  P11 P11_c01.jpg scan_box=1206,613,1291,699 size=692x700
2026-12-02 15:53:03 UTC  CROP  P12 P12_c01.jpg scan_box=317,766,489,866 size=700x407 on=G02
2026-12-02 15:53:03 UTC  CROP  P16 P16_c01.jpg scan_box=391,970,819,1085 size=700x188
2026-12-02 15:53:03 UTC  CROP  P17 P17_c01.jpg scan_box=684,1153,1082,1319 size=700x292
2026-12-02 15:53:04 UTC  CROP  P17 P17_c02.jpg scan_box=937,1372,1325,1488 size=700x209
2026-12-02 15:53:04 UTC  CROP  P22 P22_c01.jpg scan_box=661,1816,875,1890 size=700x242
2026-12-02 15:53:04 UTC  CROP  P23 P23_c01.jpg scan_box=233,1872,337,1936 size=700x431
2026-12-02 15:53:04 UTC  CROP  X01 X01_c01.jpg scan_box=714,645,802,701 size=700x445 on=G02
2026-12-02 15:53:04 UTC  CROP  P03 P03_c01.jpg scan_box=874,140,978,235 size=700x639
2026-12-02 15:53:04 UTC  CROP  P05 P05_c01.jpg scan_box=1049,260,1170,361 size=700x584
2026-12-02 15:53:04 UTC  CROP  P27 P27_c01.jpg scan_box=370,35,459,76 size=700x322 on=page.jpg
2026-12-02 15:54:50 UTC  READINGS  places=15 letters=17 seen_sha256=318ebfdbfeaccc5cf5bf77f628bec42ecea8d30ce03cede49615625be5c7ce34
2026-12-02 15:56:41 UTC  CROP  X02 X02_c01.jpg scan_box=510,395,1117,497 size=700x118 on=G01
2026-12-02 15:58:50 UTC  APPLY  places=15 changed=8 page_sha256=c4d6ac690d92494693a4223bab380442c3a87333be42845f724c326c5e4229d3 answers_sha256=44bcbb773a67d35d8e9bd16684ec11cc6ea795dfe650c54cd6ea604339549129 unknown_commands=0
2026-12-02 15:58:50 UTC  DONE  all conditions hold
```
