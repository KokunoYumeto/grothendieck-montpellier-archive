# How the run worked: Q89_04_89_019

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q89_04_89_019

Page: cote 89, scan 19. Written by tools/done.py from out/progress.log, 2026-12-02 12:01:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 5 |

| decided by | places |
|---|---|
| PAGE | 2 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 2 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:35:58 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=19
2026-12-02 11:36:37 UTC  CROP  P03 P03_c01.jpg scan_box=1074,278,1147,330 size=700x499
2026-12-02 11:36:37 UTC  CROP  P06 P06_c01.jpg scan_box=708,479,907,554 size=700x264
2026-12-02 11:36:37 UTC  CROP  P10 P10_c01.jpg scan_box=869,1096,1009,1201 size=700x525
2026-12-02 11:36:37 UTC  CROP  P14 P14_c01.jpg scan_box=1457,1403,1624,1479 size=700x319
2026-12-02 11:36:37 UTC  CROP  P15 P15_c01.jpg scan_box=806,1553,898,1612 size=700x449
2026-12-02 11:36:37 UTC  CROP  P16 P16_c01.jpg scan_box=1407,1486,1487,1590 size=538x700
2026-12-02 11:36:37 UTC  CROP  P17 P17_c01.jpg scan_box=1476,1481,1619,1593 size=700x548
2026-12-02 11:36:38 UTC  CROP  P18 P18_c01.jpg scan_box=264,1670,462,1749 size=700x279
2026-12-02 11:36:38 UTC  CROP  P19 P19_c01.jpg scan_box=1242,1605,1491,1720 size=700x323
2026-12-02 11:37:30 UTC  READINGS  places=9 letters=18 seen_sha256=44e5070bef5d91790c557fbef37d4f8b3f6e5ae68b70e3ec260c0d1b9d502e39
2026-12-02 11:38:30 UTC  CROP  P03 P03_c02.jpg scan_box=930,273,1143,340 size=700x220
2026-12-02 11:38:30 UTC  CROP  P01 P01_c01.jpg scan_box=744,70,1018,154 size=700x215
2026-12-02 11:38:30 UTC  CROP  X01 X01_c01.jpg scan_box=1288,373,1573,442 size=700x169 on=G02
2026-12-02 11:39:17 UTC  APPLY  places=9 changed=5 page_sha256=df1ba1003f46d7c92fed02a1ccd3f3097eb9b4e21a016f7722afde93dc7076eb answers_sha256=4307115b12b57b757475b340b9b01fff6f441fd404208ad958dfdfe298426d5c unknown_commands=0
2026-12-02 11:39:17 UTC  DONE  all conditions hold
2026-12-02 12:01:14 UTC  DONE  all conditions hold
```
