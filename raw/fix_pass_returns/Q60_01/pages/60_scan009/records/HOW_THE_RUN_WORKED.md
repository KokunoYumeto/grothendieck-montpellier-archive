# How the run worked: Q60_01_60_009

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q60_01_60_009

Page: cote 60, scan 9. Written by tools/done.py from out/progress.log, 2026-12-02 13:08:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 4 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 3 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 14 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 10 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:37:54 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=19
2026-12-02 12:39:07 UTC  CROP  P01 P01_c01.jpg scan_box=638,41,976,230 size=700x391
2026-12-02 12:39:07 UTC  CROP  P02 P02_c01.jpg scan_box=1064,100,1231,216 size=700x486
2026-12-02 12:39:08 UTC  CROP  P03 P03_c01.jpg scan_box=1251,125,1392,188 size=700x313
2026-12-02 12:39:08 UTC  CROP  P05 P05_c01.jpg scan_box=426,538,712,637 size=700x242
2026-12-02 12:39:08 UTC  CROP  P06 P06_c01.jpg scan_box=1329,466,1654,598 size=700x284
2026-12-02 12:39:08 UTC  CROP  P07 P07_c01.jpg scan_box=671,646,860,757 size=700x411
2026-12-02 12:39:09 UTC  CROP  P08 P08_c01.jpg scan_box=1358,789,1458,869 size=700x560
2026-12-02 12:39:09 UTC  CROP  P09 P09_c01.jpg scan_box=1497,804,1654,878 size=700x330
2026-12-02 12:39:09 UTC  CROP  P10 P10_c01.jpg scan_box=751,917,972,1002 size=700x269
2026-12-02 12:39:09 UTC  CROP  P12 P12_c01.jpg scan_box=263,1054,345,1152 size=586x700
2026-12-02 12:39:10 UTC  CROP  P13 P13_c01.jpg scan_box=499,1045,810,1134 size=700x200
2026-12-02 12:39:10 UTC  CROP  P14 P14_c01.jpg scan_box=1315,1036,1420,1088 size=700x347
2026-12-02 12:39:10 UTC  CROP  P15 P15_c01.jpg scan_box=807,1268,1049,1381 size=700x327
2026-12-02 12:39:10 UTC  CROP  P16 P16_c01.jpg scan_box=866,1455,1143,1573 size=700x298
2026-12-02 12:39:11 UTC  CROP  P18 P18_c01.jpg scan_box=821,1763,1175,1891 size=700x253
2026-12-02 12:39:11 UTC  CROP  P18 P18_c02.jpg scan_box=799,1897,1061,2033 size=700x363
2026-12-02 12:40:28 UTC  READINGS  places=16 letters=32 seen_sha256=ced735b65bed85734220fd5ef2b15ac292aff0d4340e33883787b20c074c8ed7
2026-12-02 12:41:58 UTC  APPLY  places=16 changed=5 page_sha256=1ebafee27be166df6234b16809e38f6119c4e62996f9ee76ef187562d6a8ae72 answers_sha256=10ec2de3e32bdc48c87f74cccedda0545ce5581a9fbe9f16204f064853a0fd82 unknown_commands=0
2026-12-02 12:41:59 UTC  DONE  all conditions hold
2026-12-02 13:08:26 UTC  DONE  all conditions hold
```
