# How the run worked: Q57_16_57_209

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_16_57_209

Page: cote 57, scan 209. Written by tools/done.py from out/progress.log, 2026-12-03 14:45:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 7 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 9 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 19 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 10 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:39:44 UTC  PLACES  places=21 pictures=4 his=0 placed_by_map=30
2026-12-03 14:40:45 UTC  CROP  P02 P02_c01.jpg scan_box=787,117,886,184 size=700x474
2026-12-03 14:40:45 UTC  CROP  P04 P04_c01.jpg scan_box=693,205,786,272 size=700x504
2026-12-03 14:40:45 UTC  CROP  P05 P05_c01.jpg scan_box=401,299,657,373 size=700x202
2026-12-03 14:40:45 UTC  CROP  P06 P06_c01.jpg scan_box=1445,270,1656,359 size=700x295
2026-12-03 14:40:46 UTC  CROP  P06 P06_c02.jpg scan_box=421,352,1065,442 size=700x98
2026-12-03 14:40:46 UTC  CROP  P06 P06_c03.jpg scan_box=1074,334,1714,396 size=700x68
2026-12-03 14:40:46 UTC  CROP  P07 P07_c01.jpg scan_box=325,488,408,564 size=700x641
2026-12-03 14:40:46 UTC  CROP  P09 P09_c01.jpg scan_box=1290,457,1460,526 size=700x284
2026-12-03 14:40:46 UTC  CROP  P10 P10_c01.jpg scan_box=1132,666,1446,730 size=700x143
2026-12-03 14:40:46 UTC  CROP  P11 P11_c01.jpg scan_box=880,717,1031,763 size=700x213
2026-12-03 14:40:47 UTC  CROP  P12 P12_c01.jpg scan_box=918,798,1052,887 size=700x465
2026-12-03 14:40:47 UTC  CROP  P13 P13_c01.jpg scan_box=341,896,896,962 size=700x83
2026-12-03 14:41:22 UTC  CROP  P15 P15_c01.jpg scan_box=888,925,1668,1036 size=700x100
2026-12-03 14:41:22 UTC  CROP  P17 P17_c01.jpg scan_box=1278,907,1696,979 size=700x121
2026-12-03 14:41:22 UTC  CROP  P19 P19_c01.jpg scan_box=863,1135,1107,1209 size=700x212
2026-12-03 14:41:23 UTC  CROP  P20 P20_c01.jpg scan_box=714,1201,919,1276 size=700x256
2026-12-03 14:41:23 UTC  CROP  P21 P21_c01.jpg scan_box=1243,1214,1584,1296 size=700x168
2026-12-03 14:41:23 UTC  CROP  P23 P23_c01.jpg scan_box=1354,1286,1498,1350 size=700x311
2026-12-03 14:41:23 UTC  CROP  P27 P27_c01.jpg scan_box=473,1555,647,1650 size=700x382
2026-12-03 14:41:23 UTC  CROP  P28 P28_c01.jpg scan_box=961,1531,1389,1647 size=700x190
2026-12-03 14:41:23 UTC  CROP  P30 P30_c01.jpg scan_box=406,1740,864,1840 size=700x153
2026-12-03 14:41:48 UTC  CROP  P15 P15_c02.jpg scan_box=1477,867,1641,938 size=700x303
2026-12-03 14:41:48 UTC  CROP  P06 P06_c04.jpg scan_box=1448,341,1708,394 size=700x143
2026-12-03 14:42:25 UTC  READINGS  places=21 letters=42 seen_sha256=7ec0655ca051b2dd2bc83a898d1cf80feb3ea728e421d2350aaa18af54ab6697
2026-12-03 14:43:32 UTC  CROP  P13 P13_c02.jpg scan_box=412,897,550,949 size=700x264
2026-12-03 14:43:33 UTC  CROP  X01 X01_c01.jpg scan_box=739,1579,1051,1661 size=700x184 on=G04
2026-12-03 14:45:07 UTC  APPLY  places=21 changed=10 page_sha256=ddccb95143e35691b6f53b8f112428df114d98e626d9da4d61e5b1901e97bcf9 answers_sha256=7ef54bad604ead5e72161d98a167cbbd3e411f675efd719d3c4ab8b5ceb4c7f7 unknown_commands=0
2026-12-03 14:45:07 UTC  DONE  all conditions hold
```
