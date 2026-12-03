# How the run worked: Q29_17_29_108

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_17_29_108

Page: cote 29, scan 108. Written by tools/done.py from out/progress.log, 2026-12-03 15:39:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 7 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 3 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 7 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 4 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:20:07 UTC  PLACES  places=14 pictures=8 his=0 placed_by_map=17
2026-12-03 15:22:12 UTC  CROP  P01 P01_c01.jpg scan_box=748,93,1071,178 size=700x184
2026-12-03 15:22:12 UTC  CROP  P02 P02_c01.jpg scan_box=602,196,939,301 size=700x218
2026-12-03 15:22:12 UTC  CROP  P03 P03_c01.jpg scan_box=648,343,743,420 size=700x567
2026-12-03 15:22:12 UTC  CROP  P07 P07_c01.jpg scan_box=1004,708,1442,797 size=700x142
2026-12-03 15:22:13 UTC  CROP  P09 P09_c01.jpg scan_box=1190,799,1582,876 size=700x138 on=G03
2026-12-03 15:22:13 UTC  CROP  P10 P10_c01.jpg scan_box=1032,938,1161,1011 size=700x396
2026-12-03 15:22:13 UTC  CROP  P11 P11_c01.jpg scan_box=690,1062,1052,1154 size=700x178 on=G04
2026-12-03 15:22:13 UTC  CROP  P11 P11_c02.jpg scan_box=1043,1067,1546,1152 size=700x118 on=G04
2026-12-03 15:22:14 UTC  CROP  P12 P12_c01.jpg scan_box=485,1187,749,1309 size=700x323
2026-12-03 15:22:14 UTC  CROP  P13 P13_c01.jpg scan_box=789,1186,1125,1289 size=700x215
2026-12-03 15:22:14 UTC  CROP  P14 P14_c01.jpg scan_box=1158,1192,1553,1295 size=700x183 on=G05
2026-12-03 15:22:15 UTC  CROP  P15 P15_c01.jpg scan_box=280,1307,544,1396 size=700x236
2026-12-03 15:22:15 UTC  CROP  P15 P15_c02.jpg scan_box=739,1290,978,1395 size=700x308
2026-12-03 15:22:15 UTC  CROP  P15 P15_c03.jpg scan_box=736,1393,984,1474 size=700x229
2026-12-03 15:22:16 UTC  CROP  P16 P16_c01.jpg scan_box=709,1480,971,1599 size=700x318 on=G06
2026-12-03 15:22:16 UTC  CROP  P17 P17_c01.jpg scan_box=499,1732,779,1815 size=700x208
2026-12-03 15:22:16 UTC  CROP  P17 P17_c02.jpg scan_box=863,1779,967,1860 size=700x545
2026-12-03 15:22:16 UTC  CROP  P17 P17_c03.jpg scan_box=1096,1731,1215,1809 size=700x459
2026-12-03 15:24:49 UTC  READINGS  places=14 letters=27 seen_sha256=53997299ccec32441ec9048d32c47a1efc35d7e6213cea8f8a4816a93f1e0b85
2026-12-03 15:30:27 UTC  CROP  X01 X01_c01.jpg scan_box=775,708,919,783 size=700x365 on=G03
2026-12-03 15:33:50 UTC  APPLY  places=14 changed=10 page_sha256=242d71b69dbfdcb3bba6437f5613b6e5f1c669713d598704787030b0516b28d9 answers_sha256=6c0731561aeb07fd83091abe47d9102f26fba53843c26f5d85ed4af1f7353256 unknown_commands=0
2026-12-03 15:33:51 UTC  DONE  all conditions hold
2026-12-03 15:39:07 UTC  DONE  all conditions hold
```
