# How the run worked: Q45_01_45_006

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q45_01_45_006

Page: cote 45, scan 6. Written by tools/done.py from out/progress.log, 2026-12-03 14:21:50 UTC.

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
| a letter | 6 |
| mine | 7 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 13 |
| low | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| changed, without a close-up | 1 |
| kept, on a close-up | 6 |

Changed without a close-up: P04 (none (G02 x0.94)).

## The log

```
2026-12-03 14:16:47 UTC  PLACES  places=15 pictures=4 his=0 placed_by_map=18
2026-12-03 14:17:32 UTC  CROP  P01 P01_c01.jpg scan_box=295,104,536,200 size=700x279
2026-12-03 14:17:32 UTC  CROP  P02 P02_c01.jpg scan_box=1040,115,1310,210 size=700x246
2026-12-03 14:17:32 UTC  CROP  P05 P05_c01.jpg scan_box=869,509,1084,579 size=700x228
2026-12-03 14:17:32 UTC  CROP  P06 P06_c01.jpg scan_box=1291,515,1412,572 size=700x330
2026-12-03 14:17:32 UTC  CROP  P09 P09_c01.jpg scan_box=304,820,470,904 size=700x354
2026-12-03 14:17:32 UTC  CROP  P10 P10_c01.jpg scan_box=759,1152,1088,1259 size=700x228
2026-12-03 14:17:32 UTC  CROP  P10 P10_c02.jpg scan_box=1096,1147,1347,1256 size=700x304
2026-12-03 14:17:33 UTC  CROP  P13 P13_c01.jpg scan_box=316,1537,467,1602 size=700x301
2026-12-03 14:17:33 UTC  CROP  P14 P14_c01.jpg scan_box=983,1536,1274,1638 size=700x245
2026-12-03 14:17:33 UTC  CROP  P14 P14_c02.jpg scan_box=1263,1530,1621,1649 size=700x233
2026-12-03 14:17:47 UTC  CROP  P14 P14_c03.jpg scan_box=776,1644,1287,1789 size=700x199
2026-12-03 14:17:47 UTC  CROP  P15 P15_c01.jpg scan_box=59,1606,427,1772 size=700x316
2026-12-03 14:17:47 UTC  CROP  P15 P15_c02.jpg scan_box=51,1764,381,1970 size=700x437
2026-12-03 14:17:47 UTC  CROP  P16 P16_c01.jpg scan_box=190,1957,333,2033 size=700x372
2026-12-03 14:17:47 UTC  CROP  P17 P17_c01.jpg scan_box=483,1913,632,2005 size=700x432
2026-12-03 14:17:47 UTC  CROP  P18 P18_c01.jpg scan_box=1098,1978,1476,2073 size=700x176
2026-12-03 14:17:48 UTC  CROP  P19 P19_c01.jpg scan_box=54,1087,402,1614 size=462x700 on=page.jpg
2026-12-03 14:17:48 UTC  CROP  P20 P20_c01.jpg scan_box=42,1567,429,2054 size=556x700 on=page.jpg
2026-12-03 14:18:46 UTC  READINGS  places=15 letters=26 seen_sha256=e0174d03b7ecf39cf8eddd594d65409427914199dcc6f034526794f8af07ea0a
2026-12-03 14:19:29 UTC  CROP  P15 P15_c03.jpg scan_box=144,1687,214,1739 size=700x520
2026-12-03 14:21:50 UTC  APPLY  places=15 changed=9 page_sha256=d78bb7b6684a048e76ff9fa3c43b47abdb614b210ec1a9fdcd3701244d666550 answers_sha256=c2cf22626ef9c1c9060395843a2b05cbf17bb1ea596a31f8799b24e47bc04408 unknown_commands=0
2026-12-03 14:21:50 UTC  DONE  all conditions hold
```
