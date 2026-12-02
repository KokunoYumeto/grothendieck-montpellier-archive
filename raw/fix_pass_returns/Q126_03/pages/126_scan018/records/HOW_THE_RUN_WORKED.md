# How the run worked: Q126_03_126_018

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q126_03_126_018

Page: cote 126, scan 18. Written by tools/done.py from out/progress.log, 2026-12-02 12:01:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SKELETON | 5 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 8 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:53:18 UTC  PLACES  places=15 pictures=4 his=0 placed_by_map=21
2026-12-02 11:54:46 UTC  CROP  P01 P01_c01.jpg scan_box=206,85,287,170 size=667x700
2026-12-02 11:54:46 UTC  CROP  P02 P02_c01.jpg scan_box=1328,120,1494,190 size=700x295
2026-12-02 11:54:47 UTC  CROP  P03 P03_c01.jpg scan_box=421,182,696,265 size=700x211
2026-12-02 11:54:47 UTC  CROP  P04 P04_c01.jpg scan_box=893,303,1406,414 size=700x151
2026-12-02 11:54:48 UTC  CROP  P05 P05_c01.jpg scan_box=318,517,623,628 size=700x255
2026-12-02 11:54:48 UTC  CROP  P06 P06_c01.jpg scan_box=315,606,773,744 size=700x211
2026-12-02 11:54:48 UTC  CROP  P07 P07_c01.jpg scan_box=1393,654,1610,750 size=700x310
2026-12-02 11:54:48 UTC  CROP  P10 P10_c01.jpg scan_box=637,1005,1005,1085 size=700x152
2026-12-02 11:54:49 UTC  CROP  P10 P10_c02.jpg scan_box=1296,871,1652,976 size=700x206
2026-12-02 11:54:49 UTC  CROP  P11 P11_c01.jpg scan_box=623,1074,997,1204 size=700x243
2026-12-02 11:54:49 UTC  CROP  P16 P16_c01.jpg scan_box=725,1262,992,1414 size=700x399
2026-12-02 11:54:49 UTC  CROP  P18 P18_c01.jpg scan_box=778,1619,1401,1787 size=700x189
2026-12-02 11:54:49 UTC  CROP  P19 P19_c01.jpg scan_box=1401,1697,1594,1780 size=700x301
2026-12-02 11:54:50 UTC  CROP  P20 P20_c01.jpg scan_box=1412,1868,1680,1994 size=700x329 on=page.jpg
2026-12-02 11:54:50 UTC  CROP  P21 P21_c01.jpg scan_box=589,1965,937,2048 size=700x167 on=G03
2026-12-02 11:54:50 UTC  CROP  P22 P22_c01.jpg scan_box=19,1418,118,1525 size=648x700 on=page.jpg
2026-12-02 11:55:54 UTC  READINGS  places=15 letters=28 seen_sha256=6907ae6cc3672d1c8c1c6e0c4e524b54d9c4211ca9bd2b24c9ddaa3af88d98ea
2026-12-02 11:57:43 UTC  CROP  P10 P10_c03.jpg scan_box=769,1003,998,1082 size=700x241
2026-12-02 11:57:43 UTC  CROP  P11 P11_c02.jpg scan_box=778,1102,852,1186 size=617x700
2026-12-02 12:00:11 UTC  APPLY  places=15 changed=5 page_sha256=26eeaa355f6a4fc03880eb015f2f17592bfa8f67e3c994ef420da296a1016cac answers_sha256=d93135d889859acea2c791e411544f499c23ce8490c0f01a83dd5b627a0db5c2 unknown_commands=0
2026-12-02 12:00:11 UTC  DONE  all conditions hold
2026-12-02 12:01:54 UTC  DONE  all conditions hold
```
