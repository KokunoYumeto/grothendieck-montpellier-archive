# How the run worked: Q137_15_137_072

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q137_15_137_072

Page: cote 137, scan 72. Written by tools/done.py from out/progress.log, 2026-12-03 15:04:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 7 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 9 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| changed, without a close-up | 1 |
| kept, on a close-up | 4 |
| kept, without a close-up | 2 |

Changed without a close-up: P20 (none (G05 x0.92)).

## The log

```
2026-12-03 14:57:36 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=23
2026-12-03 14:59:10 UTC  CROP  P01 P01_c01.jpg scan_box=873,122,994,222 size=700x579
2026-12-03 14:59:10 UTC  CROP  P02 P02_c01.jpg scan_box=1000,146,1133,228 size=700x432
2026-12-03 14:59:10 UTC  CROP  P03 P03_c01.jpg scan_box=1240,109,1339,212 size=673x700
2026-12-03 14:59:10 UTC  CROP  P04 P04_c01.jpg scan_box=1343,126,1449,216 size=700x594
2026-12-03 14:59:10 UTC  CROP  P06 P06_c01.jpg scan_box=538,244,625,323 size=700x636
2026-12-03 14:59:11 UTC  CROP  P07 P07_c01.jpg scan_box=810,222,1184,332 size=700x206
2026-12-03 14:59:11 UTC  CROP  P09 P09_c01.jpg scan_box=833,374,1236,483 size=700x189
2026-12-03 14:59:11 UTC  CROP  P10 P10_c01.jpg scan_box=1275,465,1406,558 size=700x497
2026-12-03 14:59:11 UTC  CROP  P11 P11_c01.jpg scan_box=490,715,979,823 size=700x155
2026-12-03 14:59:11 UTC  CROP  P11 P11_c02.jpg scan_box=991,683,1276,772 size=700x219
2026-12-03 14:59:12 UTC  CROP  P14 P14_c01.jpg scan_box=300,896,458,983 size=700x385
2026-12-03 14:59:12 UTC  CROP  P16 P16_c01.jpg scan_box=989,889,1277,978 size=700x216
2026-12-03 14:59:12 UTC  CROP  P17 P17_c01.jpg scan_box=222,1002,532,1091 size=700x201
2026-12-03 14:59:12 UTC  CROP  P18 P18_c01.jpg scan_box=376,1251,759,1362 size=700x203
2026-12-03 14:59:13 UTC  CROP  P18 P18_c02.jpg scan_box=428,1378,793,1478 size=700x192
2026-12-03 14:59:13 UTC  CROP  P21 P21_c01.jpg scan_box=1150,1957,1284,2042 size=700x444
2026-12-03 14:59:13 UTC  CROP  P22 P22_c01.jpg scan_box=1110,2003,1316,2099 size=700x326
2026-12-03 14:59:13 UTC  CROP  X01 X01_c01.jpg scan_box=719,815,880,891 size=700x330 on=G03
2026-12-03 14:59:13 UTC  CROP  X02 X02_c01.jpg scan_box=1177,795,1305,886 size=700x498 on=G03
2026-12-03 14:59:14 UTC  CROP  X03 X03_c01.jpg scan_box=850,891,984,972 size=700x423 on=G03
2026-12-03 15:00:33 UTC  READINGS  places=17 letters=30 seen_sha256=ec70ae323e9b2680c18c2e908b47b5ab5cacbc696141170eff1fe99cf93f1cbc
2026-12-03 15:01:51 UTC  CROP  P10 P10_c02.jpg scan_box=310,562,537,658 size=700x296
2026-12-03 15:04:11 UTC  APPLY  places=17 changed=15 page_sha256=0fa62ee12430afa9145ea309652b0ceb459cd44305d2bfdd9c954309d679866e answers_sha256=8214fd6abc48d4558357af00641acf0c82ab749a1bb59280574508f728e3b698 unknown_commands=0
2026-12-03 15:04:11 UTC  DONE  all conditions hold
```
