# How the run worked: Q9_20_9_013

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q9_20_9_013

Page: cote 9, scan 13. Written by tools/done.py from out/progress.log, 2026-12-02 12:25:23 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 8 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 9 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 12 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:51:04 UTC  PLACES  places=19 pictures=8 his=0 placed_by_map=31
2026-12-02 11:52:30 UTC  CROP  P01 P01_c01.jpg scan_box=831,178,979,238 size=700x284
2026-12-02 11:52:30 UTC  CROP  P02 P02_c01.jpg scan_box=660,246,821,304 size=700x252
2026-12-02 11:52:30 UTC  CROP  P03 P03_c01.jpg scan_box=865,242,960,325 size=700x612
2026-12-02 11:52:30 UTC  CROP  P04 P04_c01.jpg scan_box=1191,240,1308,311 size=700x425
2026-12-02 11:52:31 UTC  CROP  P07 P07_c01.jpg scan_box=965,463,1040,520 size=700x532
2026-12-02 11:52:31 UTC  CROP  P08 P08_c01.jpg scan_box=1091,606,1280,675 size=700x256
2026-12-02 11:52:31 UTC  CROP  P10 P10_c01.jpg scan_box=861,817,966,887 size=700x467
2026-12-02 11:52:31 UTC  CROP  P12 P12_c01.jpg scan_box=1285,814,1347,880 size=658x700
2026-12-02 11:52:31 UTC  CROP  P13 P13_c01.jpg scan_box=457,960,561,1013 size=700x357
2026-12-02 11:52:32 UTC  CROP  P14 P14_c01.jpg scan_box=1502,962,1654,1018 size=700x258
2026-12-02 11:52:32 UTC  CROP  P15 P15_c01.jpg scan_box=196,1064,378,1150 size=700x331
2026-12-02 11:52:32 UTC  CROP  P17 P17_c01.jpg scan_box=639,1159,865,1241 size=700x254
2026-12-02 11:52:32 UTC  CROP  P18 P18_c01.jpg scan_box=892,1167,974,1226 size=700x504
2026-12-02 11:52:32 UTC  CROP  P19 P19_c01.jpg scan_box=1310,1235,1427,1297 size=700x371
2026-12-02 11:52:32 UTC  CROP  P22 P22_c01.jpg scan_box=538,1562,819,1658 size=700x239
2026-12-02 11:52:33 UTC  CROP  P28 P28_c01.jpg scan_box=688,1840,1327,1933 size=700x102
2026-12-02 11:52:33 UTC  CROP  P29 P29_c01.jpg scan_box=949,1878,1053,1932 size=700x363
2026-12-02 11:52:33 UTC  CROP  P31 P31_c01.jpg scan_box=1144,2010,1331,2094 size=700x314
2026-12-02 11:52:33 UTC  CROP  P32 P32_c01.jpg scan_box=18,1503,355,1739 size=700x490 on=G07
2026-12-02 11:52:33 UTC  CROP  P32 P32_c02.jpg scan_box=15,1666,319,1965 size=700x688 on=G08
2026-12-02 11:52:33 UTC  CROP  P21 P21_c01.jpg scan_box=1203,1526,1395,1578 size=700x190 on=G07
2026-12-02 11:54:41 UTC  READINGS  places=19 letters=34 seen_sha256=49a6397782185f1f14d46a5adf702cfe4c7e39264b1e51a57cc56bbbedc2c9bf
2026-12-02 11:56:42 UTC  CROP  P22 P22_c02.jpg scan_box=544,1607,596,1652 size=700x606
2026-12-02 11:56:42 UTC  CROP  X01 X01_c01.jpg scan_box=1198,2015,1325,2075 size=700x331 on=G08
2026-12-02 11:59:12 UTC  APPLY  places=19 changed=15 page_sha256=6471bd7645fd1971ed9975bba06849d37dea2a21123e33a91ef23efccf883fb3 answers_sha256=22a39437d02949bdc2e459c401b5e5cfba932802d4fb88a29f3571dd87857ffe unknown_commands=0
2026-12-02 11:59:12 UTC  DONE  all conditions hold
2026-12-02 12:25:23 UTC  DONE  all conditions hold
```
