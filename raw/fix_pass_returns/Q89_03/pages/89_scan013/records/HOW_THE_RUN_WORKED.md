# How the run worked: Q89_03_89_013

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q89_03_89_013

Page: cote 89, scan 13. Written by tools/done.py from out/progress.log, 2026-12-02 12:52:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 12 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 12 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:13:14 UTC  PLACES  places=18 pictures=6 his=0 placed_by_map=20
2026-12-02 12:14:45 UTC  CROP  P01 P01_c01.jpg scan_box=1106,14,1270,97 size=700x354
2026-12-02 12:14:45 UTC  CROP  P01 P01_c02.jpg scan_box=1419,18,1598,99 size=700x317
2026-12-02 12:14:46 UTC  CROP  P02 P02_c01.jpg scan_box=710,245,872,304 size=700x255
2026-12-02 12:14:46 UTC  CROP  P03 P03_c01.jpg scan_box=404,412,475,477 size=700x641
2026-12-02 12:14:46 UTC  CROP  P04 P04_c01.jpg scan_box=1121,373,1270,435 size=700x291
2026-12-02 12:14:46 UTC  CROP  P06 P06_c01.jpg scan_box=349,1112,605,1203 size=700x249
2026-12-02 12:14:47 UTC  CROP  P06 P06_c02.jpg scan_box=502,1194,772,1289 size=700x246
2026-12-02 12:14:47 UTC  CROP  P06 P06_c03.jpg scan_box=1265,1056,1498,1154 size=700x294
2026-12-02 12:14:47 UTC  CROP  P07 P07_c01.jpg scan_box=436,1283,764,1415 size=700x282
2026-12-02 12:14:47 UTC  CROP  P08 P08_c01.jpg scan_box=956,1305,1074,1382 size=700x457
2026-12-02 12:14:48 UTC  CROP  P09 P09_c01.jpg scan_box=1205,1335,1266,1392 size=700x654
2026-12-02 12:14:48 UTC  CROP  P10 P10_c01.jpg scan_box=1402,1331,1472,1386 size=700x550
2026-12-02 12:14:48 UTC  CROP  P11 P11_c01.jpg scan_box=1451,1598,1623,1734 size=700x553
2026-12-02 12:14:48 UTC  CROP  P12 P12_c01.jpg scan_box=411,1741,897,1875 size=700x193
2026-12-02 12:14:49 UTC  CROP  P15 P15_c01.jpg scan_box=280,2116,393,2184 size=700x421
2026-12-02 12:14:49 UTC  CROP  P16 P16_c01.jpg scan_box=744,2081,1120,2158 size=700x143
2026-12-02 12:14:49 UTC  CROP  P17 P17_c01.jpg scan_box=868,2166,1128,2253 size=700x234
2026-12-02 12:14:49 UTC  CROP  P18 P18_c01.jpg scan_box=1365,2243,1492,2314 size=700x391
2026-12-02 12:14:49 UTC  CROP  P20 P20_c01.jpg scan_box=1574,2247,1667,2330 size=700x625
2026-12-02 12:16:19 UTC  READINGS  places=18 letters=36 seen_sha256=80ea3edd1e9d95390bcf13a7ac8fc97010388b77410c4e0658aa88cfdcb9ca86
2026-12-02 12:19:16 UTC  APPLY  places=18 changed=3 page_sha256=244587dd783ec6dd1d49d4b3a983776a832f8bf977b029ff094ea4887b512ce2 answers_sha256=3317d4f03623db5ae944b1b1df1f4506d02f986bc90aa8e523711da39948ea5e unknown_commands=0
2026-12-02 12:19:16 UTC  DONE  all conditions hold
2026-12-02 12:49:52 UTC  APPLY  places=18 changed=4 page_sha256=6e254d275e0835aa8888b31802961621fb49870c107b312340bb81ddbc686e1c answers_sha256=ed5d3cb2215f824e2c9419115ea27be1890934bb8ac0d848a88633d42168112d unknown_commands=0
2026-12-02 12:49:52 UTC  DONE  all conditions hold
2026-12-02 12:52:54 UTC  DONE  all conditions hold
```
