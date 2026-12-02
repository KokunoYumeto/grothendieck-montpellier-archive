# How the run worked: Q27_02_27_010

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q27_02_27_010

Page: cote 27, scan 10. Written by tools/done.py from out/progress.log, 2026-12-02 09:24:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 6 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 1 |
| SENSE | 3 |
| SKELETON | 3 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 10 |
| low | 3 |
| medium | 8 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:47:10 UTC  PLACES  places=21 pictures=5 his=0 placed_by_map=23
2026-12-02 08:48:18 UTC  CROP  P01 P01_c01.jpg scan_box=924,26,1244,108 size=700x179
2026-12-02 08:48:18 UTC  CROP  P02 P02_c01.jpg scan_box=334,173,615,253 size=700x199
2026-12-02 08:48:18 UTC  CROP  P03 P03_c01.jpg scan_box=924,174,1005,238 size=700x553
2026-12-02 08:48:18 UTC  CROP  P04 P04_c01.jpg scan_box=453,266,545,336 size=700x533
2026-12-02 08:48:18 UTC  CROP  P05 P05_c01.jpg scan_box=693,277,862,342 size=700x269
2026-12-02 08:48:18 UTC  CROP  P06 P06_c01.jpg scan_box=1050,285,1272,360 size=700x236
2026-12-02 08:48:19 UTC  CROP  P07 P07_c01.jpg scan_box=290,373,553,448 size=700x200
2026-12-02 08:48:19 UTC  CROP  P08 P08_c01.jpg scan_box=302,470,372,558 size=557x700
2026-12-02 08:48:19 UTC  CROP  P09 P09_c01.jpg scan_box=706,856,1072,940 size=700x161
2026-12-02 08:48:19 UTC  CROP  P11 P11_c01.jpg scan_box=574,1250,694,1327 size=700x449
2026-12-02 08:48:19 UTC  CROP  P12 P12_c01.jpg scan_box=726,1308,889,1355 size=700x202
2026-12-02 08:48:19 UTC  CROP  P13 P13_c01.jpg scan_box=679,1339,820,1392 size=700x263
2026-12-02 08:48:20 UTC  CROP  P14 P14_c01.jpg scan_box=451,1345,654,1442 size=700x334
2026-12-02 08:48:20 UTC  CROP  P15 P15_c01.jpg scan_box=1100,1240,1620,1362 size=700x164
2026-12-02 08:48:20 UTC  CROP  P17 P17_c01.jpg scan_box=1028,1452,1341,1531 size=700x177
2026-12-02 08:48:20 UTC  CROP  P19 P19_c01.jpg scan_box=353,1602,760,1692 size=700x155 on=G04
2026-12-02 08:48:20 UTC  CROP  P20 P20_c01.jpg scan_box=1247,1636,1537,1707 size=700x171
2026-12-02 08:48:20 UTC  CROP  P21 P21_c01.jpg scan_box=1000,1811,1384,1909 size=700x179 on=G05
2026-12-02 08:48:21 UTC  CROP  P22 P22_c01.jpg scan_box=1283,1885,1619,1983 size=700x204 on=G05
2026-12-02 08:48:21 UTC  CROP  P23 P23_c01.jpg scan_box=609,2034,761,2120 size=700x396
2026-12-02 08:49:25 UTC  READINGS  places=21 letters=40 seen_sha256=33c5a0eacafb1767c4c1544e3dc42b84d800b008eb9732acad9ca7c486716ede
2026-12-02 08:50:55 UTC  CROP  P24 P24_c01.jpg scan_box=149,103,227,204 size=541x700
2026-12-02 08:52:51 UTC  APPLY  places=21 changed=12 page_sha256=88c4ae846c4c2304a7e3ae6ca3047e33d0d1907f1a4b711855b996fe0c150b06 answers_sha256=bcc2e180c501d0f3aa1436fbf7565352b29c9627b8177b92ec0a62d9f8cb7a45 unknown_commands=0
2026-12-02 08:52:51 UTC  DONE  all conditions hold
2026-12-02 09:24:33 UTC  DONE  all conditions hold
```
