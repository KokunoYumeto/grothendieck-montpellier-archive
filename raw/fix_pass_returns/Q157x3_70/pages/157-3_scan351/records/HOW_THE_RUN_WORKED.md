# How the run worked: Q157x3_70_157-3_351

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_70_157-3_351

Page: cote 157-3, scan 351. Written by tools/done.py from out/progress.log, 2026-12-03 20:15:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 6 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:11:23 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=19
2026-12-03 20:11:34 UTC  CROP  P01 P01_c01.jpg scan_box=557,199,931,295 size=700x180
2026-12-03 20:11:34 UTC  CROP  P03 P03_c01.jpg scan_box=236,402,502,496 size=700x247
2026-12-03 20:11:34 UTC  CROP  P05 P05_c01.jpg scan_box=501,467,1074,680 size=700x260
2026-12-03 20:11:34 UTC  CROP  P05 P05_c02.jpg scan_box=1261,458,1527,689 size=700x608
2026-12-03 20:11:34 UTC  CROP  P06 P06_c01.jpg scan_box=564,783,1079,1001 size=700x296
2026-12-03 20:11:34 UTC  CROP  P08 P08_c01.jpg scan_box=245,1108,525,1214 size=700x265 on=G03
2026-12-03 20:11:34 UTC  CROP  P09 P09_c01.jpg scan_box=586,1148,938,1419 size=700x539
2026-12-03 20:11:34 UTC  CROP  P09 P09_c02.jpg scan_box=1091,1084,1635,1445 size=700x465
2026-12-03 20:11:34 UTC  CROP  P11 P11_c01.jpg scan_box=274,1557,741,1671 size=700x171
2026-12-03 20:11:34 UTC  CROP  P15 P15_c01.jpg scan_box=1440,1667,1657,1798 size=700x423
2026-12-03 20:11:35 UTC  CROP  P17 P17_c01.jpg scan_box=1372,1843,1651,1968 size=700x314
2026-12-03 20:11:35 UTC  CROP  P18 P18_c01.jpg scan_box=415,1986,832,2098 size=700x188
2026-12-03 20:11:35 UTC  CROP  P19 P19_c01.jpg scan_box=910,2029,1599,2247 size=700x221
2026-12-03 20:11:35 UTC  CROP  P20 P20_c01.jpg scan_box=25,1751,263,2007 size=651x700 on=G04
2026-12-03 20:11:35 UTC  CROP  X01 X01_c01.jpg scan_box=1325,1434,1573,1522 size=700x248 on=G04
2026-12-03 20:13:06 UTC  READINGS  places=12 letters=12 seen_sha256=6124498c07e983da1b66209b4da512de5783680cf7f4578e31cf672145805c39
2026-12-03 20:13:58 UTC  APPLY-STOPPED  row P01: the choice is open, so the reading is a doubt mark \unsure{a|b} with the readings the ink allows, the favoured first; it is 'p_{0!}(e_V)=e_{V'_0}'.
2026-12-03 20:14:04 UTC  APPLY  places=12 changed=7 page_sha256=0667493b49042827eec64a6ed351ace144941638e662e985158c95d86ce92d49 answers_sha256=7a4234380fd9b58d7e1a8c76a550a6a2af4f69453aabcc1c973177a2b5531e35 unknown_commands=0
2026-12-03 20:14:04 UTC  DONE  all conditions hold
2026-12-03 20:15:28 UTC  DONE  all conditions hold
```
