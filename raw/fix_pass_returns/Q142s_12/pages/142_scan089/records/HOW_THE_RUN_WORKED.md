# How the run worked: Q142s_12_142_089

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q142s_12_142_089

Page: cote 142, scan 89. Written by tools/done.py from out/progress.log, 2026-12-02 15:49:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 3 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:45:03 UTC  PLACES  places=7 pictures=6 his=0 placed_by_map=18
2026-12-02 15:46:00 UTC  CROP  P01 P01_c01.jpg scan_box=307,41,640,140 size=700x208
2026-12-02 15:46:00 UTC  CROP  P02 P02_c01.jpg scan_box=1005,16,1393,140 size=700x224
2026-12-02 15:46:00 UTC  CROP  P02 P02_c02.jpg scan_box=764,58,1090,132 size=700x159
2026-12-02 15:46:00 UTC  CROP  P03 P03_c01.jpg scan_box=512,293,871,420 size=700x248
2026-12-02 15:46:00 UTC  CROP  P03 P03_c02.jpg scan_box=869,269,1393,414 size=700x194
2026-12-02 15:46:01 UTC  CROP  P08 P08_c01.jpg scan_box=319,770,535,881 size=700x360
2026-12-02 15:46:01 UTC  CROP  P14 P14_c01.jpg scan_box=841,1551,1232,1666 size=700x206
2026-12-02 15:46:01 UTC  CROP  P15 P15_c01.jpg scan_box=1343,1527,1671,1639 size=700x239 on=page.jpg
2026-12-02 15:46:27 UTC  CROP  P03 P03_c03.jpg scan_box=1244,247,1492,383 size=700x384 on=page.jpg
2026-12-02 15:47:21 UTC  READINGS  places=7 letters=11 seen_sha256=2564471f1acb146b161fdebfaff2f33013b7c0ae72c4b80f5c95b260e3223248
2026-12-02 15:48:26 UTC  CROP  P15 P15_c02.jpg scan_box=1595,1559,1677,1653 size=611x700
2026-12-02 15:48:26 UTC  CROP  X01 X01_c01.jpg scan_box=1409,1941,1497,2008 size=700x533 on=G06
2026-12-02 15:49:28 UTC  APPLY  places=7 changed=4 page_sha256=447ea7431e630ed02b697dd09641b01c73f0e6b45f3eaaf61b70670637321bfa answers_sha256=e938537eacf1baf7c8b8cc653e1564b8e55bc30a6d4269253be5ada919547981 unknown_commands=0
2026-12-02 15:49:28 UTC  DONE  all conditions hold
```
