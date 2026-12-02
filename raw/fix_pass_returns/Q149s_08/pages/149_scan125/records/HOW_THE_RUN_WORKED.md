# How the run worked: Q149s_08_149_125

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q149s_08_149_125

Page: cote 149, scan 125. Written by tools/done.py from out/progress.log, 2026-12-02 16:31:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| open | 2 |

| decided by | places |
|---|---|
| PAGE | 4 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 7 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 16:26:05 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=11
2026-12-02 16:26:51 UTC  CROP  P01 P01_c01.jpg scan_box=349,297,462,406 size=700x675
2026-12-02 16:26:51 UTC  CROP  P02 P02_c01.jpg scan_box=674,282,822,395 size=700x534
2026-12-02 16:26:51 UTC  CROP  P03 P03_c01.jpg scan_box=317,813,426,935 size=625x700
2026-12-02 16:26:51 UTC  CROP  P04 P04_c01.jpg scan_box=771,931,1152,1056 size=700x230
2026-12-02 16:26:51 UTC  CROP  P05 P05_c01.jpg scan_box=803,1169,1140,1305 size=700x282
2026-12-02 16:26:51 UTC  CROP  P06 P06_c01.jpg scan_box=1325,1198,1463,1316 size=700x599
2026-12-02 16:26:52 UTC  CROP  P07 P07_c01.jpg scan_box=295,1379,443,1523 size=700x681 on=page.jpg
2026-12-02 16:26:52 UTC  CROP  P08 P08_c01.jpg scan_box=848,1486,1001,1606 size=700x549
2026-12-02 16:26:52 UTC  CROP  P09 P09_c01.jpg scan_box=1263,1799,1370,1888 size=700x582
2026-12-02 16:26:52 UTC  CROP  X01 X01_c01.jpg scan_box=456,816,675,925 size=700x348 on=G02
2026-12-02 16:27:33 UTC  CROP  P04 P04_c02.jpg scan_box=1046,931,1155,1046 size=663x700
2026-12-02 16:27:33 UTC  CROP  X02 X02_c01.jpg scan_box=872,192,1079,272 size=700x271 on=G01
2026-12-02 16:27:55 UTC  READINGS  places=10 letters=20 seen_sha256=9e8650f8f1bdf1455e6ec91b75afce4df338bd95e2f41238608f57ca70933303
2026-12-02 16:30:54 UTC  APPLY  places=10 changed=2 page_sha256=2e2d8b8ec68e9f99a0093a6d70d0091846b914c635d97eafda50417fad669a7d answers_sha256=a622797b8384fcd78dc59a5dc2c728c48d835315020c28fd49ed69b1da673625 unknown_commands=0
2026-12-02 16:30:54 UTC  DONE  all conditions hold
2026-12-02 16:31:58 UTC  DONE  all conditions hold
```
