# How the run worked: Q156x5s_04_156-5_032

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x5s_04_156-5_032

Page: cote 156-5, scan 32. Written by tools/done.py from out/progress.log, 2026-12-02 16:37:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 5 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 6 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 8 |
| low | 3 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 16:25:34 UTC  PLACES  places=17 pictures=6 his=0 placed_by_map=31
2026-12-02 16:26:27 UTC  CROP  P01 P01_c01.jpg scan_box=274,114,435,192 size=700x339
2026-12-02 16:26:27 UTC  CROP  P02 P02_c01.jpg scan_box=567,115,632,172 size=700x614
2026-12-02 16:26:27 UTC  CROP  P03 P03_c01.jpg scan_box=1064,73,1193,176 size=700x559
2026-12-02 16:26:27 UTC  CROP  P05 P05_c01.jpg scan_box=1495,157,1580,235 size=700x642
2026-12-02 16:26:27 UTC  CROP  P07 P07_c01.jpg scan_box=838,237,1036,341 size=700x368
2026-12-02 16:26:27 UTC  CROP  P08 P08_c01.jpg scan_box=1063,248,1216,340 size=700x421
2026-12-02 16:26:28 UTC  CROP  P09 P09_c01.jpg scan_box=1249,226,1633,354 size=700x233
2026-12-02 16:26:28 UTC  CROP  P10 P10_c01.jpg scan_box=1479,344,1662,436 size=700x352
2026-12-02 16:26:28 UTC  CROP  P11 P11_c01.jpg scan_box=1223,418,1354,510 size=700x492
2026-12-02 16:26:28 UTC  CROP  P12 P12_c01.jpg scan_box=749,534,858,626 size=700x591
2026-12-02 16:26:28 UTC  CROP  P16 P16_c01.jpg scan_box=687,737,975,875 size=700x335
2026-12-02 16:26:28 UTC  CROP  P17 P17_c01.jpg scan_box=513,1055,1149,1241 size=700x205 on=G03
2026-12-02 16:26:29 UTC  CROP  P18 P18_c01.jpg scan_box=777,1278,1006,1437 size=700x486 on=G03
2026-12-02 16:26:29 UTC  CROP  P22 P22_c01.jpg scan_box=484,1658,1104,1770 size=700x126 on=G04
2026-12-02 16:26:29 UTC  CROP  P22 P22_c02.jpg scan_box=1050,1654,1570,1738 size=700x113 on=G04
2026-12-02 16:26:29 UTC  CROP  P26 P26_c01.jpg scan_box=278,2169,413,2242 size=700x379
2026-12-02 16:26:29 UTC  CROP  P28 P28_c01.jpg scan_box=388,2223,591,2297 size=700x255
2026-12-02 16:26:29 UTC  CROP  P34 P34_c01.jpg scan_box=19,1407,680,2002 size=700x630 on=M01
2026-12-02 16:27:44 UTC  READINGS  places=17 letters=23 seen_sha256=6da2770832e979c29988bdc8a9030280fcf0c206cb0a40c0ddeb676dc9317855
2026-12-02 16:28:12 UTC  CROP  P06 P06_c01.jpg scan_box=501,320,613,410 size=700x562 on=G01
2026-12-02 16:28:12 UTC  CROP  X01 X01_c01.jpg scan_box=1354,1311,1587,1420 size=700x327 on=G04
2026-12-02 16:28:13 UTC  CROP  X02 X02_c01.jpg scan_box=13,1153,314,1453 size=700x698 on=M01
2026-12-02 16:29:39 UTC  APPLY  places=17 changed=11 page_sha256=a601edca59733f99bc90cc0450c960bd569f96f0bb21683d677acab7960a8b94 answers_sha256=7bab5679146fcdfee7962869bea39c4faf82033254f7279d032bdfbfb9760eb9 unknown_commands=0
2026-12-02 16:29:40 UTC  DONE  all conditions hold
2026-12-02 16:37:31 UTC  DONE  all conditions hold
```
