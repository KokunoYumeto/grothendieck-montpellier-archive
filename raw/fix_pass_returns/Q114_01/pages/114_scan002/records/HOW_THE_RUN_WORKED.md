# How the run worked: Q114_01_114_002

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q114_01_114_002

Page: cote 114, scan 2. Written by tools/done.py from out/progress.log, 2026-12-02 09:52:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SKELETON | 7 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 14 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 10 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:06:25 UTC  PLACES  places=18 pictures=2 his=0 placed_by_map=15
2026-12-02 09:07:34 UTC  CROP  P01 P01_c01.jpg scan_box=214,189,370,234 size=700x202
2026-12-02 09:07:34 UTC  CROP  P02 P02_c01.jpg scan_box=259,227,515,294 size=700x183
2026-12-02 09:07:35 UTC  CROP  P04 P04_c01.jpg scan_box=503,317,797,389 size=700x171
2026-12-02 09:07:35 UTC  CROP  P05 P05_c01.jpg scan_box=393,378,539,450 size=700x345
2026-12-02 09:07:35 UTC  CROP  P06 P06_c01.jpg scan_box=844,358,961,458 size=700x598
2026-12-02 09:07:35 UTC  CROP  P07 P07_c01.jpg scan_box=182,474,249,544 size=670x700
2026-12-02 09:07:35 UTC  CROP  P08 P08_c01.jpg scan_box=180,515,238,581 size=615x700
2026-12-02 09:07:36 UTC  CROP  P09 P09_c01.jpg scan_box=298,554,583,612 size=700x142
2026-12-02 09:07:36 UTC  CROP  P10 P10_c01.jpg scan_box=279,716,386,800 size=700x550
2026-12-02 09:07:36 UTC  CROP  P11 P11_c01.jpg scan_box=575,715,721,779 size=700x307
2026-12-02 09:07:36 UTC  CROP  P12 P12_c01.jpg scan_box=981,682,1272,783 size=700x243
2026-12-02 09:07:36 UTC  CROP  P12 P12_c02.jpg scan_box=338,768,720,831 size=700x115
2026-12-02 09:07:37 UTC  CROP  P13 P13_c01.jpg scan_box=1123,499,1213,616 size=538x700 on=G01
2026-12-02 09:07:37 UTC  CROP  P14 P14_c01.jpg scan_box=1259,498,1326,821 size=145x700 on=G01
2026-12-02 09:07:37 UTC  CROP  P15 P15_c01.jpg scan_box=148,918,222,1001 size=624x700
2026-12-02 09:07:37 UTC  CROP  P16 P16_c01.jpg scan_box=879,970,975,1030 size=700x438
2026-12-02 09:07:37 UTC  CROP  P19 P19_c01.jpg scan_box=1401,285,1488,363 size=700x628 on=G01
2026-12-02 09:07:37 UTC  CROP  P20 P20_c01.jpg scan_box=1402,421,1715,511 size=700x201 on=G01
2026-12-02 09:08:39 UTC  READINGS  places=18 letters=33 seen_sha256=2ad6186b827fff3457537c64bacf77d0e7e38577552cb4ebb09c8597cda6940c
2026-12-02 09:10:15 UTC  CROP  X01 X01_c01.jpg scan_box=81,142,164,190 size=700x405 on=G01
2026-12-02 09:10:15 UTC  CROP  P03 P03_c01.jpg scan_box=844,270,942,339 size=700x493 on=G01
2026-12-02 09:12:04 UTC  APPLY  places=18 changed=8 page_sha256=38bd61eae6195f28b69860f3523231bfa39eb3fcb2834541ea9ac1351d0290a4 answers_sha256=5d4d2fd327c4fdd0396bcf57358d02e19f5d40217663eb75af689450c75c4d5c unknown_commands=0
2026-12-02 09:12:04 UTC  DONE  all conditions hold
2026-12-02 09:52:51 UTC  DONE  all conditions hold
```
