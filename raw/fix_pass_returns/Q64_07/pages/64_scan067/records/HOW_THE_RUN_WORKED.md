# How the run worked: Q64_07_64_067

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_07_64_067

Page: cote 64, scan 67. Written by tools/done.py from out/progress.log, 2026-12-02 13:10:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 6 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 13 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:51:46 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=23
2026-12-02 12:54:38 UTC  CROP  P01 P01_c01.jpg scan_box=486,16,828,87 size=700x145
2026-12-02 12:54:38 UTC  CROP  P02 P02_c01.jpg scan_box=794,15,1129,171 size=700x326
2026-12-02 12:54:38 UTC  CROP  P04 P04_c01.jpg scan_box=465,295,836,488 size=700x364
2026-12-02 12:54:38 UTC  CROP  P04 P04_c02.jpg scan_box=915,366,1036,487 size=700x700
2026-12-02 12:54:39 UTC  CROP  P04 P04_c03.jpg scan_box=1242,253,1606,464 size=700x406
2026-12-02 12:54:39 UTC  CROP  P05 P05_c01.jpg scan_box=618,527,698,601 size=700x648
2026-12-02 12:54:39 UTC  CROP  P07 P07_c01.jpg scan_box=294,651,375,750 size=573x700
2026-12-02 12:54:40 UTC  CROP  P08 P08_c01.jpg scan_box=575,715,1024,874 size=700x248
2026-12-02 12:54:40 UTC  CROP  P08 P08_c02.jpg scan_box=1039,696,1467,838 size=700x232
2026-12-02 12:54:40 UTC  CROP  P11 P11_c01.jpg scan_box=1077,979,1190,1070 size=700x564
2026-12-02 12:54:41 UTC  CROP  P12 P12_c01.jpg scan_box=288,1146,585,1255 size=700x257
2026-12-02 12:54:41 UTC  CROP  P13 P13_c01.jpg scan_box=1419,1057,1532,1148 size=700x564
2026-12-02 12:54:41 UTC  CROP  P14 P14_c01.jpg scan_box=610,1358,906,1484 size=700x298
2026-12-02 12:54:42 UTC  CROP  P14 P14_c02.jpg scan_box=1414,1319,1659,1433 size=700x326
2026-12-02 12:54:42 UTC  CROP  P15 P15_c01.jpg scan_box=622,1548,1075,1739 size=700x295
2026-12-02 12:54:42 UTC  CROP  P16 P16_c01.jpg scan_box=292,1770,555,1888 size=700x314
2026-12-02 12:54:43 UTC  CROP  P17 P17_c01.jpg scan_box=998,1760,1123,1844 size=700x470
2026-12-02 12:54:43 UTC  CROP  P19 P19_c01.jpg scan_box=1133,1921,1657,2037 size=700x155
2026-12-02 12:54:43 UTC  CROP  P20 P20_c01.jpg scan_box=653,2082,713,2152 size=600x700
2026-12-02 12:54:44 UTC  CROP  P21 P21_c01.jpg scan_box=1059,2055,1251,2121 size=700x241
2026-12-02 12:54:44 UTC  CROP  X01 X01_c01.jpg scan_box=768,899,948,970 size=700x276 on=G03
2026-12-02 12:54:44 UTC  CROP  X02 X02_c01.jpg scan_box=318,1989,438,2075 size=700x502 on=G05
2026-12-02 12:56:30 UTC  READINGS  places=16 letters=31 seen_sha256=afa90142a07c161732c256eaad9bcaff94cc601c82f6bc248567e66377695567
2026-12-02 12:59:51 UTC  APPLY  places=16 changed=10 page_sha256=397341473c1ba177dfa9d5b1315e67b78d9b0b3002ae1a6981957f433b9796be answers_sha256=09e1edcaac7eaf457c5a6258807d1a898f0a056f2f5d1722446ba64184891a56 unknown_commands=0
2026-12-02 12:59:51 UTC  DONE  all conditions hold
2026-12-02 13:10:13 UTC  DONE  all conditions hold
```
