# How the run worked: Q57_12_57_188

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_12_57_188

Page: cote 57, scan 188. Written by tools/done.py from out/progress.log, 2026-12-03 16:04:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 2 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| low | 4 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:38:22 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=19
2026-12-03 15:39:54 UTC  CROP  P01 P01_c01.jpg scan_box=1022,34,1662,174 size=700x153 on=page.jpg
2026-12-03 15:39:55 UTC  CROP  P01 P01_c02.jpg scan_box=1296,52,1544,112 size=700x169
2026-12-03 15:39:55 UTC  CROP  P02 P02_c01.jpg scan_box=248,211,341,265 size=700x406
2026-12-03 15:39:55 UTC  CROP  P03 P03_c01.jpg scan_box=872,195,1045,286 size=700x368
2026-12-03 15:39:56 UTC  CROP  P05 P05_c01.jpg scan_box=872,466,1147,583 size=700x298
2026-12-03 15:39:56 UTC  CROP  P05 P05_c02.jpg scan_box=1293,477,1433,563 size=700x430
2026-12-03 15:39:57 UTC  CROP  P06 P06_c01.jpg scan_box=963,739,1084,833 size=700x544
2026-12-03 15:39:57 UTC  CROP  P07 P07_c01.jpg scan_box=1500,755,1621,843 size=700x509
2026-12-03 15:39:57 UTC  CROP  P08 P08_c01.jpg scan_box=895,878,972,948 size=700x636
2026-12-03 15:39:58 UTC  CROP  P09 P09_c01.jpg scan_box=1238,859,1380,942 size=700x409
2026-12-03 15:39:58 UTC  CROP  P12 P12_c01.jpg scan_box=1022,1222,1169,1285 size=700x300
2026-12-03 15:39:58 UTC  CROP  P14 P14_c01.jpg scan_box=338,1989,481,2054 size=700x318
2026-12-03 15:39:59 UTC  CROP  P16 P16_c01.jpg scan_box=1078,1958,1240,2044 size=700x372
2026-12-03 15:39:59 UTC  CROP  P18 P18_c01.jpg scan_box=340,2073,455,2130 size=700x347
2026-12-03 15:39:59 UTC  CROP  P20 P20_c01.jpg scan_box=39,345,468,756 size=700x671
2026-12-03 15:41:20 UTC  CROP  P03 P03_c02.jpg scan_box=983,201,1041,265 size=634x700
2026-12-03 15:42:04 UTC  READINGS  places=13 letters=26 seen_sha256=b07dada7c24ff36c82cbeac77db2a26d86643bf768770a4fbf3ce3c798247be0
2026-12-03 15:47:07 UTC  APPLY  places=13 changed=6 page_sha256=7b26d7624c60c22ab72a3c63c4d41f183ef5c34508e2ff5102cd58e9486d0e34 answers_sha256=052efc1d508d35f0b29cc728682de4c23385aa8ba49859fc7a880db1aab7d511 unknown_commands=0
2026-12-03 15:47:07 UTC  DONE  all conditions hold
2026-12-03 16:04:17 UTC  DONE  all conditions hold
```
