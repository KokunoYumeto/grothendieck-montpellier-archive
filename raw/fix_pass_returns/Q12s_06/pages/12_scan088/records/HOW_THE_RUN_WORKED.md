# How the run worked: Q12s_06_12_088

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q12s_06_12_088

Page: cote 12, scan 88. Written by tools/done.py from out/progress.log, 2026-12-02 15:48:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 1 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:45:37 UTC  PLACES  places=6 pictures=4 his=0 placed_by_map=10
2026-12-02 15:46:26 UTC  CROP  P01 P01_c01.jpg scan_box=304,55,436,134 size=700x419
2026-12-02 15:46:26 UTC  CROP  P03 P03_c01.jpg scan_box=1544,63,1673,145 size=700x445
2026-12-02 15:46:26 UTC  CROP  P06 P06_c01.jpg scan_box=369,634,708,725 size=700x188
2026-12-02 15:46:26 UTC  CROP  P07 P07_c01.jpg scan_box=1126,1064,1406,1143 size=700x198
2026-12-02 15:46:26 UTC  CROP  P08 P08_c01.jpg scan_box=888,1478,1066,1564 size=700x338
2026-12-02 15:46:27 UTC  CROP  P09 P09_c01.jpg scan_box=1268,1699,1389,1784 size=700x492
2026-12-02 15:46:27 UTC  CROP  P09 P09_c02.jpg scan_box=1371,1704,1589,1782 size=700x250
2026-12-02 15:47:11 UTC  READINGS  places=6 letters=7 seen_sha256=aa4c6f7905d32d2c93eb00cfe41cc3383fc8819d01dfda23cc0b25dd835aa306
2026-12-02 15:48:13 UTC  CROP  P07 P07_c02.jpg scan_box=506,1100,650,1190 size=700x437 on=G02
2026-12-02 15:48:54 UTC  APPLY  places=6 changed=4 page_sha256=5d2314e1ba8318d567c8b4e20c90035d527ca049d5e14992e6347c20c8b24ace answers_sha256=8182cb596f9d1f377580d4bc5b2574675d59d1080303505dfe6c58b5207aa3b7 unknown_commands=0
2026-12-02 15:48:54 UTC  DONE  all conditions hold
```
