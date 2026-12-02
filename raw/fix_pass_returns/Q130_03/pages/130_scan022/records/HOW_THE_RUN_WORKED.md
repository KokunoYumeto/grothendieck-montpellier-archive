# How the run worked: Q130_03_130_022

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q130_03_130_022

Page: cote 130, scan 22. Written by tools/done.py from out/progress.log, 2026-12-02 12:52:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 3 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:32:13 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=18
2026-12-02 12:33:41 UTC  CROP  P01 P01_c01.jpg scan_box=234,54,416,194 size=700x538
2026-12-02 12:33:41 UTC  CROP  P02 P02_c01.jpg scan_box=597,217,1116,437 size=700x297
2026-12-02 12:33:41 UTC  CROP  P03 P03_c01.jpg scan_box=302,413,423,500 size=700x503
2026-12-02 12:33:41 UTC  CROP  P04 P04_c01.jpg scan_box=227,444,645,517 size=700x122
2026-12-02 12:33:41 UTC  CROP  P06 P06_c01.jpg scan_box=1745,373,2021,465 size=700x233
2026-12-02 12:33:41 UTC  CROP  P07 P07_c01.jpg scan_box=1653,446,2011,532 size=700x168
2026-12-02 12:33:42 UTC  CROP  P08 P08_c01.jpg scan_box=280,683,525,769 size=700x246
2026-12-02 12:33:42 UTC  CROP  P11 P11_c01.jpg scan_box=693,771,936,852 size=700x233
2026-12-02 12:33:42 UTC  CROP  P12 P12_c01.jpg scan_box=459,846,736,933 size=700x220
2026-12-02 12:34:41 UTC  CROP  P13 P13_c01.jpg scan_box=997,850,1260,930 size=700x213 on=G03
2026-12-02 12:34:41 UTC  CROP  P14 P14_c01.jpg scan_box=418,947,804,1055 size=700x196 on=G03
2026-12-02 12:34:41 UTC  CROP  P15 P15_c01.jpg scan_box=777,1013,1132,1157 size=700x284
2026-12-02 12:34:41 UTC  CROP  P15 P15_c02.jpg scan_box=1238,1011,1479,1139 size=700x372
2026-12-02 12:34:42 UTC  CROP  P18 P18_c01.jpg scan_box=182,1369,692,1549 size=700x247 on=page.jpg
2026-12-02 12:34:42 UTC  CROP  P20 P20_c01.jpg scan_box=1232,1491,1852,1625 size=700x151 on=page.jpg
2026-12-02 12:35:52 UTC  READINGS  places=14 letters=27 seen_sha256=ddc0c4bbadd38594b2c262755df90f1cb277c927ed45e22866f8b3415fec1e4e
2026-12-02 12:37:32 UTC  CROP  P03 P03_c02.jpg scan_box=251,422,334,480 size=700x489
2026-12-02 12:37:32 UTC  CROP  P15 P15_c03.jpg scan_box=1570,1002,2052,1183 size=700x263
2026-12-02 12:39:16 UTC  CROP  P08 P08_c02.jpg scan_box=355,701,406,764 size=567x700
2026-12-02 12:41:04 UTC  APPLY  places=14 changed=7 page_sha256=66e3c5a3b173131be6150b21847b869b7fd1b5d779d03fcfea96e4e63630f843 answers_sha256=cd3e56b8e19722c125367d0e136610943aac59c1096d8db187a5a8aa5341baaf unknown_commands=0
2026-12-02 12:41:05 UTC  DONE  all conditions hold
2026-12-02 12:52:11 UTC  DONE  all conditions hold
```
