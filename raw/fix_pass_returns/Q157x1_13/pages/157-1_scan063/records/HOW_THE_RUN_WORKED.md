# How the run worked: Q157x1_13_157-1_063

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_13_157-1_063

Page: cote 157-1, scan 63. Written by tools/done.py from out/progress.log, 2026-12-03 16:07:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:26:56 UTC  PLACES  places=12 pictures=6 his=0 placed_by_map=26
2026-12-03 15:28:57 UTC  CROP  P02 P02_c01.jpg scan_box=834,64,1197,189 size=700x241
2026-12-03 15:28:58 UTC  CROP  P04 P04_c01.jpg scan_box=789,172,903,233 size=700x375
2026-12-03 15:28:59 UTC  CROP  P11 P11_c01.jpg scan_box=205,503,618,615 size=700x190 on=G02
2026-12-03 15:29:00 UTC  CROP  P12 P12_c01.jpg scan_box=1365,472,1610,563 size=700x260 on=G02
2026-12-03 15:29:00 UTC  CROP  P14 P14_c01.jpg scan_box=1395,569,1548,666 size=700x444
2026-12-03 15:29:01 UTC  CROP  P15 P15_c01.jpg scan_box=895,678,1109,781 size=700x337
2026-12-03 15:29:02 UTC  CROP  P16 P16_c01.jpg scan_box=1497,779,1632,861 size=700x425
2026-12-03 15:29:03 UTC  CROP  P17 P17_c01.jpg scan_box=570,925,854,1010 size=700x210
2026-12-03 15:29:03 UTC  CROP  P19 P19_c01.jpg scan_box=472,1229,715,1315 size=700x248
2026-12-03 15:29:05 UTC  CROP  P20 P20_c01.jpg scan_box=1232,1326,1448,1441 size=700x373
2026-12-03 15:29:05 UTC  CROP  P21 P21_c01.jpg scan_box=333,1661,808,1782 size=700x178
2026-12-03 15:29:06 UTC  CROP  P27 P27_c01.jpg scan_box=7,11,471,539 size=615x700 on=page.jpg
2026-12-03 15:29:06 UTC  CROP  P27 P27_c02.jpg scan_box=342,243,861,648 size=700x546
2026-12-03 15:31:20 UTC  READINGS  places=12 letters=12 seen_sha256=7f592f2618eba44add06dba0efa9ea11d5ace4aa721ca6639d8fa2cef2ae4747
2026-12-03 15:32:33 UTC  CROP  P14 P14_c02.jpg scan_box=465,708,564,818 size=630x700
2026-12-03 15:32:33 UTC  CROP  P27 P27_c03.jpg scan_box=891,12,1175,297 size=698x700 on=G01
2026-12-03 15:32:34 UTC  CROP  X01 X01_c01.jpg scan_box=999,2268,1100,2344 size=700x527 on=G05
2026-12-03 15:32:34 UTC  CROP  X02 X02_c01.jpg scan_box=1214,214,1392,307 size=700x366 on=G01
2026-12-03 15:35:45 UTC  APPLY  places=12 changed=12 page_sha256=cf99de21752f7fc313fe817204c480c151b470dfc3ff6e1c6084cb40eb0ffdc1 answers_sha256=99c58a8011469d53f852ee952dba51b71f7ed5b9293a960317bb06130abb7826 unknown_commands=0
2026-12-03 15:35:45 UTC  DONE  all conditions hold
2026-12-03 16:00:12 UTC  APPLY  places=12 changed=12 page_sha256=cf99de21752f7fc313fe817204c480c151b470dfc3ff6e1c6084cb40eb0ffdc1 answers_sha256=de856e381820783795e328e462f436a2dab4c3f3fb0c50186db14bd32b00c52e unknown_commands=0
2026-12-03 16:00:12 UTC  DONE  all conditions hold
2026-12-03 16:07:21 UTC  DONE  all conditions hold
```
