# How the run worked: Q130_05_130_036

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q130_05_130_036

Page: cote 130, scan 36. Written by tools/done.py from out/progress.log, 2026-12-02 13:07:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| SKELETON | 4 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 5 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:31:00 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=21
2026-12-02 12:32:13 UTC  CROP  P01 P01_c01.jpg scan_box=392,103,472,152 size=700x429
2026-12-02 12:32:13 UTC  CROP  P04 P04_c01.jpg scan_box=418,420,689,508 size=700x227
2026-12-02 12:32:14 UTC  CROP  P06 P06_c01.jpg scan_box=567,657,749,751 size=700x362
2026-12-02 12:32:14 UTC  CROP  P06 P06_c02.jpg scan_box=1369,611,1625,763 size=700x416
2026-12-02 12:32:15 UTC  CROP  P10 P10_c01.jpg scan_box=1159,1173,1305,1239 size=700x316
2026-12-02 12:32:15 UTC  CROP  P11 P11_c01.jpg scan_box=318,1311,642,1398 size=700x188
2026-12-02 12:32:16 UTC  CROP  P13 P13_c01.jpg scan_box=483,1416,586,1513 size=700x659
2026-12-02 12:32:16 UTC  CROP  P16 P16_c01.jpg scan_box=717,1577,850,1651 size=700x389
2026-12-02 12:32:17 UTC  CROP  P20 P20_c01.jpg scan_box=1050,1979,1345,2064 size=700x202
2026-12-02 12:33:44 UTC  READINGS  places=9 letters=18 seen_sha256=d3d718a1ae377a3e745f5310c34ef26fcfb99fa62ca7b04b3986aaa03ad6e265
2026-12-02 12:34:25 UTC  CROP  P20 P20_c02.jpg scan_box=816,1970,906,2052 size=700x638
2026-12-02 12:35:30 UTC  APPLY  places=9 changed=3 page_sha256=6908a6a7aba2b75984930e781c8328edc26a613ae3540583b2988a4fb5bd52a2 answers_sha256=d06703df454aef57812c6a24a148a868d0bfd7aa32df240185cdfbbde83e81c0 unknown_commands=0
2026-12-02 12:35:30 UTC  DONE  all conditions hold
2026-12-02 13:07:15 UTC  DONE  all conditions hold
```
