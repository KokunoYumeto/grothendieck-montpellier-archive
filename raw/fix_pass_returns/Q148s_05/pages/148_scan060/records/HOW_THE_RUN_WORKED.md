# How the run worked: Q148s_05_148_060

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q148s_05_148_060

Page: cote 148, scan 60. Written by tools/done.py from out/progress.log, 2026-12-02 15:48:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 1 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| SKELETON | 4 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 7 |
| low | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:45:09 UTC  PLACES  places=9 pictures=5 his=0 placed_by_map=21
2026-12-02 15:45:52 UTC  CROP  P06 P06_c01.jpg scan_box=1116,514,1439,603 size=700x193
2026-12-02 15:45:53 UTC  CROP  P07 P07_c01.jpg scan_box=930,626,1329,742 size=700x204
2026-12-02 15:45:53 UTC  CROP  P08 P08_c01.jpg scan_box=974,738,1342,842 size=700x198
2026-12-02 15:45:53 UTC  CROP  P09 P09_c01.jpg scan_box=1422,867,1664,940 size=700x211
2026-12-02 15:45:53 UTC  CROP  P10 P10_c01.jpg scan_box=413,976,617,1055 size=700x271
2026-12-02 15:45:53 UTC  CROP  P11 P11_c01.jpg scan_box=698,975,892,1050 size=700x271
2026-12-02 15:45:53 UTC  CROP  P14 P14_c01.jpg scan_box=744,1397,906,1485 size=700x380
2026-12-02 15:45:54 UTC  CROP  P19 P19_c01.jpg scan_box=366,1762,599,1862 size=700x300
2026-12-02 15:45:54 UTC  CROP  P21 P21_c01.jpg scan_box=586,2239,761,2293 size=700x216
2026-12-02 15:45:54 UTC  CROP  X01 X01_c01.jpg scan_box=1294,95,1474,213 size=700x459 on=G01
2026-12-02 15:46:32 UTC  READINGS  places=9 letters=15 seen_sha256=e5d2b8aef0de8110ab60673242e55d9360ef9453b61bf157b7ec076a937dc8de
2026-12-02 15:47:09 UTC  CROP  X01 X01_c02.jpg scan_box=1425,1478,1587,1553 size=700x324 on=G03
2026-12-02 15:47:36 UTC  CROP  X02 X02_c01.jpg scan_box=275,738,391,851 size=700x682 on=G02
2026-12-02 15:48:18 UTC  APPLY  places=9 changed=4 page_sha256=c51ea7f46b2dda8e8866ff2c1ffe4846122d40e425710330173fc70b5d6f3b49 answers_sha256=14d8f39ddd962084c9e2770f0422e03b9af6909fc0399008dba8896f09943c8d unknown_commands=0
2026-12-02 15:48:18 UTC  DONE  all conditions hold
```
