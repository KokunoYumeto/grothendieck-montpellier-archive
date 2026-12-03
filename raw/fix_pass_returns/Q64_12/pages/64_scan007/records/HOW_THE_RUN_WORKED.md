# How the run worked: Q64_12_64_007

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_12_64_007

Page: cote 64, scan 7. Written by tools/done.py from out/progress.log, 2026-12-03 11:57:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SKELETON | 6 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 15 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| changed, without a close-up | 1 |
| kept, on a close-up | 6 |
| kept, without a close-up | 2 |

Changed without a close-up: P05 (none (G01 x1.00)).

## The log

```
2026-12-03 11:46:19 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=17
2026-12-03 11:47:58 UTC  CROP  P01 P01_c01.jpg scan_box=633,60,707,120 size=700x568
2026-12-03 11:47:58 UTC  CROP  P04 P04_c01.jpg scan_box=539,280,791,375 size=700x264
2026-12-03 11:47:58 UTC  CROP  P07 P07_c01.jpg scan_box=272,864,356,932 size=700x567
2026-12-03 11:47:58 UTC  CROP  P08 P08_c01.jpg scan_box=543,1000,732,1107 size=700x396
2026-12-03 11:47:58 UTC  CROP  P08 P08_c02.jpg scan_box=918,975,1114,1094 size=700x425
2026-12-03 11:47:59 UTC  CROP  P09 P09_c01.jpg scan_box=1268,1141,1503,1244 size=700x307
2026-12-03 11:47:59 UTC  CROP  P10 P10_c01.jpg scan_box=1405,1176,1566,1245 size=700x300
2026-12-03 11:47:59 UTC  CROP  P12 P12_c01.jpg scan_box=683,1283,1209,1372 size=700x118
2026-12-03 11:47:59 UTC  CROP  P13 P13_c01.jpg scan_box=432,1584,609,1670 size=700x340
2026-12-03 11:47:59 UTC  CROP  P13 P13_c02.jpg scan_box=694,1530,1254,1693 size=700x204
2026-12-03 11:47:59 UTC  CROP  P14 P14_c01.jpg scan_box=886,1647,1047,1732 size=700x370
2026-12-03 11:48:00 UTC  CROP  P15 P15_c01.jpg scan_box=1086,1646,1193,1713 size=700x438
2026-12-03 11:48:00 UTC  CROP  P16 P16_c01.jpg scan_box=1359,1594,1496,1703 size=700x557
2026-12-03 11:48:00 UTC  CROP  P18 P18_c01.jpg scan_box=5,46,429,418 size=700x614
2026-12-03 11:48:00 UTC  CROP  P18 P18_c02.jpg scan_box=5,261,443,522 size=700x417
2026-12-03 11:48:00 UTC  CROP  P19 P19_c01.jpg scan_box=5,498,252,725 size=700x643
2026-12-03 11:48:00 UTC  CROP  P20 P20_c01.jpg scan_box=103,2118,810,2345 size=700x225 on=G04
2026-12-03 11:48:01 UTC  CROP  P21 P21_c01.jpg scan_box=825,2029,1339,2307 size=700x379 on=G04
2026-12-03 11:48:01 UTC  CROP  P21 P21_c02.jpg scan_box=1341,2021,1543,2270 size=568x700 on=G04
2026-12-03 11:49:06 UTC  CROP  P18 P18_c03.jpg scan_box=313,46,646,319 size=700x574
2026-12-03 11:49:06 UTC  CROP  P19 P19_c02.jpg scan_box=9,467,309,726 size=700x604
2026-12-03 11:51:05 UTC  READINGS  places=18 letters=36 seen_sha256=9726224e0a07504d956a13a3fa5076fd337839c36b0e2f26c766d4210d838b83
2026-12-03 11:53:04 UTC  CROP  P20 P20_c02.jpg scan_box=295,2103,549,2195 size=700x254 on=G04
2026-12-03 11:57:02 UTC  APPLY  places=18 changed=10 page_sha256=9f6a55fc7fe92b6d31af7fb275a6f32182f877513efdf1d6e6e3d0dfaaf284b9 answers_sha256=41295added43b6ee010421e99e0fd9deac1cf78f12e57b1af4daa5efa7a7fc51 unknown_commands=0
2026-12-03 11:57:02 UTC  DONE  all conditions hold
```
