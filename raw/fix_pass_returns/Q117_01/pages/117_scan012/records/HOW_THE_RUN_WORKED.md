# How the run worked: Q117_01_117_012

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q117_01_117_012

Page: cote 117, scan 12. Written by tools/done.py from out/progress.log, 2026-12-02 13:28:06 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:55:10 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=11
2026-12-02 12:56:44 UTC  CROP  P01 P01_c01.jpg scan_box=639,323,793,592 size=401x700
2026-12-02 12:56:45 UTC  CROP  P01 P01_c02.jpg scan_box=1051,323,1346,442 size=700x282
2026-12-02 12:56:45 UTC  CROP  P02 P02_c01.jpg scan_box=483,597,793,751 size=700x348
2026-12-02 12:56:45 UTC  CROP  P03 P03_c01.jpg scan_box=832,703,1225,881 size=700x317
2026-12-02 12:56:45 UTC  CROP  P05 P05_c01.jpg scan_box=224,1197,350,1290 size=700x517
2026-12-02 12:56:46 UTC  CROP  P06 P06_c01.jpg scan_box=458,1147,640,1309 size=700x623
2026-12-02 12:56:46 UTC  CROP  P06 P06_c02.jpg scan_box=683,1144,874,1297 size=700x561
2026-12-02 12:56:46 UTC  CROP  P07 P07_c01.jpg scan_box=560,1349,871,1494 size=700x326
2026-12-02 12:56:47 UTC  CROP  P07 P07_c02.jpg scan_box=584,1490,893,1636 size=700x331
2026-12-02 12:56:47 UTC  CROP  P08 P08_c01.jpg scan_box=1031,1816,1256,1916 size=700x311
2026-12-02 12:56:47 UTC  CROP  P09 P09_c01.jpg scan_box=250,1967,453,2065 size=700x338
2026-12-02 12:56:48 UTC  CROP  P12 P12_c01.jpg scan_box=11,613,601,1214 size=687x700 on=page.jpg
2026-12-02 12:57:27 UTC  CROP  P02 P02_c02.jpg scan_box=205,632,331,751 size=700x661
2026-12-02 12:57:27 UTC  CROP  P12 P12_c02.jpg scan_box=7,688,402,1350 size=418x700 on=page.jpg
2026-12-02 12:58:11 UTC  CROP  P03 P03_c02.jpg scan_box=969,717,1109,836 size=700x595
2026-12-02 12:58:54 UTC  READINGS  places=9 letters=17 seen_sha256=a5a983d470cca66212bec411cba149af7e0316b39327a1bc14a5234b48ab1ccd
2026-12-02 13:01:43 UTC  APPLY  places=9 changed=4 page_sha256=4c7dffd0a3891c3153baa0f5a00ed50492ce92a9313d6d2c29981d08fd41d5ff answers_sha256=e1b91d90b9700f504a2e634db834ca2d71f36b751b2a07e07dbad08e42bed949 unknown_commands=0
2026-12-02 13:01:43 UTC  DONE  all conditions hold
2026-12-02 13:28:06 UTC  DONE  all conditions hold
```
