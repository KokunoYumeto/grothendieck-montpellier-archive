# How the run worked: QA13A_34_106

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run QA13A_34_106

Page: cote 34, scan 106. Written by tools/done.py from out/progress.log, 2026-12-01 12:50:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 10 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 12:27:38 UTC  PLACES  places=16 pictures=3 his=0 placed_by_map=16
2026-12-01 12:27:53 UTC  CROP  P01 P01_c01.jpg scan_box=1045,51,1242,150 size=700x352
2026-12-01 12:27:53 UTC  CROP  P02 P02_c01.jpg scan_box=392,136,554,217 size=700x350
2026-12-01 12:27:54 UTC  CROP  P03 P03_c01.jpg scan_box=1148,129,1374,230 size=700x313
2026-12-01 12:27:54 UTC  CROP  P03 P03_c02.jpg scan_box=1408,137,1595,240 size=700x386
2026-12-01 12:27:54 UTC  CROP  P04 P04_c01.jpg scan_box=505,258,551,339 size=398x700
2026-12-01 12:27:54 UTC  CROP  P05 P05_c01.jpg scan_box=595,236,805,346 size=700x367
2026-12-01 12:27:54 UTC  CROP  P06 P06_c01.jpg scan_box=320,425,561,538 size=700x328
2026-12-01 12:27:54 UTC  CROP  P06 P06_c02.jpg scan_box=543,422,801,518 size=700x260
2026-12-01 12:27:54 UTC  CROP  P06 P06_c03.jpg scan_box=953,415,1299,513 size=700x198
2026-12-01 12:28:04 UTC  CROP  P07 P07_c01.jpg scan_box=873,496,1312,569 size=700x116
2026-12-01 12:28:04 UTC  CROP  P07 P07_c02.jpg scan_box=995,560,1399,624 size=700x111
2026-12-01 12:28:04 UTC  CROP  P08 P08_c01.jpg scan_box=553,711,637,807 size=612x700
2026-12-01 12:28:05 UTC  CROP  P09 P09_c01.jpg scan_box=1305,677,1501,759 size=700x293
2026-12-01 12:28:05 UTC  CROP  P10 P10_c01.jpg scan_box=531,807,702,862 size=700x225
2026-12-01 12:28:05 UTC  CROP  P11 P11_c01.jpg scan_box=1001,964,1083,1033 size=700x589
2026-12-01 12:28:05 UTC  CROP  P13 P13_c01.jpg scan_box=667,1062,1277,1165 size=700x118
2026-12-01 12:28:05 UTC  CROP  P16 P16_c01.jpg scan_box=725,1250,961,1353 size=700x306
2026-12-01 12:28:33 UTC  READINGS  places=16 letters=26 seen_sha256=582157f6bb5c0dd6cfd58bdc00ef6bde1c871d3a404b011047dc68bf1851f7b2
2026-12-01 12:28:48 UTC  CROP  P14 P14_c01.jpg scan_box=828,1195,1029,1245 size=700x174
2026-12-01 12:28:48 UTC  CROP  P15 P15_c01.jpg scan_box=1234,1147,1412,1225 size=700x307
2026-12-01 12:28:48 UTC  CROP  P07 P07_c03.jpg scan_box=1375,550,1550,603 size=700x212
2026-12-01 12:28:48 UTC  CROP  P15 P15_c02.jpg scan_box=303,1286,486,1347 size=700x233
2026-12-01 12:29:12 UTC  APPLY  places=16 changed=5 page_sha256=1a23b96e2f1f7de9a653712b38947201863a0e9c2bf3fd703140b7eeaa651cb5 answers_sha256=c850a3aa0f681f5a679badbf245e5f0b30ad811adfe92028e65d6982e9dfb550 unknown_commands=0
2026-12-01 12:29:22 UTC  DONE  all conditions hold
2026-12-01 12:44:42 UTC  DONE  all conditions hold
2026-12-01 12:49:53 UTC  APPLY  places=16 changed=6 page_sha256=c1e067651ed8cf6f8f217b66364351105b19ccdf31f299f11c3dace39aaec86f answers_sha256=4d3de8cb301952fba67227e679e104003cb5cf90f3a608dd8b6a5f82b73c49d4 unknown_commands=0
2026-12-01 12:49:53 UTC  DONE  all conditions hold
2026-12-01 12:50:11 UTC  DONE  all conditions hold
```
