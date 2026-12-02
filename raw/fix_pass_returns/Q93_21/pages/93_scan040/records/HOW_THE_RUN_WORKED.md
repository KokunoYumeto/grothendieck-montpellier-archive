# How the run worked: Q93_21_93_040

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_21_93_040

Page: cote 93, scan 40. Written by tools/done.py from out/progress.log, 2026-12-02 14:19:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 3 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 4 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

3 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:18:54 UTC  PLACES  places=3 pictures=2 his=0 placed_by_map=11
2026-12-02 13:20:01 UTC  CROP  P01 P01_c01.jpg scan_box=1561,136,1711,208 size=700x336
2026-12-02 13:20:01 UTC  CROP  P06 P06_c01.jpg scan_box=908,343,1005,426 size=700x599
2026-12-02 13:20:01 UTC  CROP  P06 P06_c02.jpg scan_box=987,343,1094,426 size=700x543
2026-12-02 13:20:01 UTC  CROP  P10 P10_c01.jpg scan_box=1412,428,1702,499 size=700x171
2026-12-02 13:20:46 UTC  READINGS  places=3 letters=6 seen_sha256=2f8ee535fb8ff58991971e679d7ff084bf811119a99d091dbdce77f5e42a65a0
2026-12-02 13:21:46 UTC  CROP  X01 X01_c01.jpg scan_box=1185,214,1386,278 size=700x223 on=G01
2026-12-02 13:21:46 UTC  CROP  X02 X02_c01.jpg scan_box=1210,278,1285,354 size=691x700 on=G01
2026-12-02 13:23:21 UTC  APPLY  places=3 changed=3 page_sha256=3c7ff0faa3f70493125b47705c77dcb94b1128c11e68740d7601b3383a685ba0 answers_sha256=6f75ae14cb62a67b309d52916b60369792d287b415c12fbd44ec3ccc1a3907ee unknown_commands=0
2026-12-02 13:23:22 UTC  DONE  all conditions hold
2026-12-02 14:19:20 UTC  DONE  all conditions hold
```
