# How the run worked: P78_10_78_052

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P78_10_78_052

Page: cote 78, scan 52. Written by tools/done.py from out/progress.log, 2026-12-02 08:18:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SENSE | 3 |
| SKELETON | 4 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 12 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:07:49 UTC  PLACES  places=19 pictures=6 his=0 placed_by_map=29
2026-12-02 08:09:39 UTC  CROP  P03 P03_c01.jpg scan_box=409,191,525,276 size=700x513
2026-12-02 08:09:39 UTC  CROP  P04 P04_c01.jpg scan_box=1096,138,1322,270 size=700x409
2026-12-02 08:09:39 UTC  CROP  P07 P07_c01.jpg scan_box=600,243,1093,350 size=700x152
2026-12-02 08:09:40 UTC  CROP  P07 P07_c02.jpg scan_box=381,386,507,459 size=700x406
2026-12-02 08:09:40 UTC  CROP  P07 P07_c03.jpg scan_box=564,408,1021,525 size=700x179
2026-12-02 08:09:40 UTC  CROP  P08 P08_c01.jpg scan_box=762,459,1258,542 size=700x117
2026-12-02 08:09:40 UTC  CROP  P09 P09_c01.jpg scan_box=288,645,622,727 size=700x172
2026-12-02 08:09:40 UTC  CROP  P10 P10_c01.jpg scan_box=639,636,1223,739 size=700x123
2026-12-02 08:09:40 UTC  CROP  P11 P11_c01.jpg scan_box=1298,604,1649,725 size=700x241
2026-12-02 08:09:41 UTC  CROP  P12 P12_c01.jpg scan_box=538,744,977,835 size=700x145
2026-12-02 08:09:41 UTC  CROP  P14 P14_c01.jpg scan_box=1492,829,1674,915 size=700x331
2026-12-02 08:09:41 UTC  CROP  P16 P16_c01.jpg scan_box=887,916,1324,1012 size=700x154
2026-12-02 08:09:41 UTC  CROP  P18 P18_c01.jpg scan_box=699,1009,1068,1115 size=700x201
2026-12-02 08:09:41 UTC  CROP  P19 P19_c01.jpg scan_box=782,1096,1000,1180 size=700x270
2026-12-02 08:09:42 UTC  CROP  P20 P20_c01.jpg scan_box=543,1151,734,1236 size=700x312
2026-12-02 08:09:42 UTC  CROP  P20 P20_c02.jpg scan_box=815,1147,1411,1232 size=700x100
2026-12-02 08:09:42 UTC  CROP  P20 P20_c03.jpg scan_box=693,1219,869,1368 size=700x593
2026-12-02 08:09:42 UTC  CROP  P20 P20_c04.jpg scan_box=611,1330,953,1406 size=700x156
2026-12-02 08:09:42 UTC  CROP  P22 P22_c01.jpg scan_box=1406,1348,1616,1442 size=700x313
2026-12-02 08:09:43 UTC  CROP  P23 P23_c01.jpg scan_box=821,1430,1127,1532 size=700x233
2026-12-02 08:09:43 UTC  CROP  P24 P24_c01.jpg scan_box=497,1594,941,1733 size=700x219
2026-12-02 08:09:43 UTC  CROP  P26 P26_c01.jpg scan_box=806,1693,1228,1791 size=700x163
2026-12-02 08:09:43 UTC  CROP  P28 P28_c01.jpg scan_box=1340,1845,1430,1903 size=700x451
2026-12-02 08:09:43 UTC  CROP  P30 P30_c01.jpg scan_box=14,1257,399,1688 size=625x700 on=G05
2026-12-02 08:11:55 UTC  READINGS  places=19 letters=38 seen_sha256=020a2abc4b89c76ac26263d43808cb0837b857ab38f60489ae2124bf492924b5
2026-12-02 08:13:28 UTC  CROP  P18 P18_c02.jpg scan_box=560,911,689,1014 size=700x559
2026-12-02 08:13:28 UTC  CROP  P26 P26_c02.jpg scan_box=1126,1718,1340,1835 size=700x383
2026-12-02 08:13:29 UTC  CROP  P28 P28_c02.jpg scan_box=743,1909,833,2006 size=649x700
2026-12-02 08:17:12 UTC  APPLY  places=19 changed=10 page_sha256=abbbeab07fbfb545c3a4c56e39b7a7fc0892ca7cd2289eb28140094f790e8b9f answers_sha256=f463307c61a07b6f755a721fa95a08b5cf2de3e75b06c334dc801139c2e8d918 unknown_commands=0
2026-12-02 08:17:12 UTC  DONE  all conditions hold
2026-12-02 08:18:32 UTC  DONE  all conditions hold
```
