# How the run worked: Q11_29_11_009

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q11_29_11_009

Page: cote 11, scan 9. Written by tools/done.py from out/progress.log, 2026-12-02 13:16:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 1 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 2 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:50:16 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=10
2026-12-02 12:51:16 UTC  CROP  P01 P01_c01.jpg scan_box=398,59,457,99 size=700x475
2026-12-02 12:51:16 UTC  CROP  P02 P02_c01.jpg scan_box=724,48,894,120 size=700x296
2026-12-02 12:51:16 UTC  CROP  P03 P03_c01.jpg scan_box=1108,544,1197,671 size=491x700
2026-12-02 12:51:16 UTC  CROP  P04 P04_c01.jpg scan_box=477,719,891,793 size=700x125
2026-12-02 12:51:17 UTC  CROP  P06 P06_c01.jpg scan_box=502,891,984,1158 size=700x388
2026-12-02 12:51:17 UTC  CROP  P08 P08_c01.jpg scan_box=551,1748,909,1840 size=700x180
2026-12-02 12:51:17 UTC  CROP  P08 P08_c02.jpg scan_box=927,1745,1233,1812 size=700x153
2026-12-02 12:51:17 UTC  CROP  P10 P10_c01.jpg scan_box=565,2019,743,2116 size=700x381
2026-12-02 12:51:17 UTC  CROP  P10 P10_c02.jpg scan_box=858,2006,1095,2104 size=700x289
2026-12-02 12:51:18 UTC  CROP  X01 X01_c01.jpg scan_box=480,286,1000,605 size=700x429 on=page.jpg
2026-12-02 12:51:18 UTC  CROP  P07 P07_c01.jpg scan_box=474,1495,574,1589 size=700x658 on=G03
2026-12-02 12:52:15 UTC  READINGS  places=8 letters=16 seen_sha256=22492bcf2ba8777d3b990567dae34427f3b98de7acd102e692c4d4a2a94887bf
2026-12-02 12:53:00 UTC  CROP  X02 X02_c01.jpg scan_box=400,1406,506,1458 size=700x343 on=G03
2026-12-02 12:53:00 UTC  CROP  X03 X03_c01.jpg scan_box=479,1501,572,1585 size=700x632 on=G03
2026-12-02 12:54:35 UTC  APPLY  places=8 changed=8 page_sha256=6179b980be0622bdc698db1fa9d639429318431ccdb355b0fb08763d02d9105f answers_sha256=31b1cc2659700157c4c72de5269ce432915a69cda07a173d42262a5b3de2743d unknown_commands=0
2026-12-02 12:54:35 UTC  DONE  all conditions hold
2026-12-02 13:16:27 UTC  DONE  all conditions hold
```
