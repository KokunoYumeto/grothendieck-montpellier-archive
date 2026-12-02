# How the run worked: Q149s_01_149_023

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q149s_01_149_023

Page: cote 149, scan 23. Written by tools/done.py from out/progress.log, 2026-12-02 15:44:06 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 1 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:37:51 UTC  PLACES  places=9 pictures=5 his=0 placed_by_map=25
2026-12-02 15:39:02 UTC  CROP  P06 P06_c01.jpg scan_box=847,420,1061,550 size=700x425
2026-12-02 15:39:02 UTC  CROP  P06 P06_c02.jpg scan_box=1361,385,1613,485 size=700x278
2026-12-02 15:39:03 UTC  CROP  P08 P08_c01.jpg scan_box=1550,521,1650,622 size=693x700
2026-12-02 15:39:03 UTC  CROP  P09 P09_c01.jpg scan_box=323,743,640,858 size=700x254
2026-12-02 15:39:04 UTC  CROP  P09 P09_c02.jpg scan_box=1064,733,1217,826 size=700x425
2026-12-02 15:39:04 UTC  CROP  P10 P10_c01.jpg scan_box=785,952,1056,1078 size=700x325
2026-12-02 15:39:04 UTC  CROP  P16 P16_c01.jpg scan_box=1133,1304,1403,1402 size=700x254
2026-12-02 15:39:05 UTC  CROP  P18 P18_c01.jpg scan_box=306,1748,539,1834 size=700x258
2026-12-02 15:39:05 UTC  CROP  P21 P21_c01.jpg scan_box=837,1938,1130,2043 size=700x251
2026-12-02 15:39:06 UTC  CROP  P25 P25_c01.jpg scan_box=1460,2256,1603,2325 size=700x338
2026-12-02 15:40:12 UTC  CROP  X01 X01_c01.jpg scan_box=1335,1160,1538,1276 size=700x400 on=G02
2026-12-02 15:41:13 UTC  READINGS  places=9 letters=10 seen_sha256=0a7f64b30fc898b03c5b1e08eecf9a66e27990a3580e00b777fd06395ae02d42
2026-12-02 15:44:06 UTC  APPLY  places=9 changed=7 page_sha256=4db77c6e5dd06a98f5d6d38fceccc898e414891667cd9ff49d996d89533c5532 answers_sha256=3c95be033ab8a8a6e793f2c8bdf55acb1acccedc46fdd25ba31c6a6c3a5186f8 unknown_commands=0
2026-12-02 15:44:06 UTC  DONE  all conditions hold
```
