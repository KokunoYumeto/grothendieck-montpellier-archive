# How the run worked: Q142s_03_142_020

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q142s_03_142_020

Page: cote 142, scan 20. Written by tools/done.py from out/progress.log, 2026-12-02 15:52:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 5 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 2 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:49:05 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=11
2026-12-02 15:49:43 UTC  CROP  P01 P01_c01.jpg scan_box=849,301,1124,406 size=700x267
2026-12-02 15:49:44 UTC  CROP  P02 P02_c01.jpg scan_box=1129,417,1302,502 size=700x344
2026-12-02 15:49:44 UTC  CROP  P04 P04_c01.jpg scan_box=514,945,703,1035 size=700x333
2026-12-02 15:49:45 UTC  CROP  P06 P06_c01.jpg scan_box=1286,1116,1444,1205 size=700x394
2026-12-02 15:49:45 UTC  CROP  P07 P07_c01.jpg scan_box=440,1288,759,1383 size=700x208
2026-12-02 15:49:46 UTC  CROP  P08 P08_c01.jpg scan_box=1414,1198,1603,1306 size=700x400
2026-12-02 15:49:46 UTC  CROP  P09 P09_c01.jpg scan_box=766,1379,916,1468 size=700x415
2026-12-02 15:49:47 UTC  CROP  P10 P10_c01.jpg scan_box=253,1502,755,1596 size=700x131
2026-12-02 15:49:47 UTC  CROP  P11 P11_c01.jpg scan_box=1148,1455,1510,1572 size=700x226
2026-12-02 15:50:45 UTC  READINGS  places=10 letters=13 seen_sha256=c7a778c0ce2beebd6c35f47f6fc241fbd67936b9acb4925d1d99ab00a13e2fa7
2026-12-02 15:51:46 UTC  CROP  X01 X01_c01.jpg scan_box=527,1477,754,1568 size=700x281 on=G04
2026-12-02 15:51:46 UTC  CROP  P10 P10_c02.jpg scan_box=268,1531,495,1604 size=700x225
2026-12-02 15:52:40 UTC  APPLY  places=10 changed=7 page_sha256=48711218338bdcdf3ffa9b349cc3acbb07c386db09693b911bf82f0b051fb5b7 answers_sha256=52261b070e7f190ff0cd4c0f05640e2a7b2d185ebde21e3b3ca5a2179aab3926 unknown_commands=0
2026-12-02 15:52:40 UTC  DONE  all conditions hold
```
