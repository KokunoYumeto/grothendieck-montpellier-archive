# How the run worked: Q22_01_22_002

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q22_01_22_002

Page: cote 22, scan 2. Written by tools/done.py from out/progress.log, 2026-12-02 12:59:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 3 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:23:34 UTC  PLACES  places=10 pictures=6 his=0 placed_by_map=13
2026-12-02 12:25:15 UTC  CROP  P02 P02_c01.jpg scan_box=1535,570,1602,636 size=700x690 on=page.jpg
2026-12-02 12:25:15 UTC  CROP  P03 P03_c01.jpg scan_box=948,588,1107,656 size=700x299
2026-12-02 12:25:15 UTC  CROP  P16 P16_c01.jpg scan_box=73,566,235,678 size=700x484
2026-12-02 12:25:16 UTC  CROP  P17 P17_c01.jpg scan_box=1478,639,1702,747 size=700x338
2026-12-02 12:25:16 UTC  CROP  P19 P19_c01.jpg scan_box=61,870,239,975 size=700x413
2026-12-02 12:25:16 UTC  CROP  P20 P20_c01.jpg scan_box=1400,1202,1698,1352 size=700x352
2026-12-02 12:25:16 UTC  CROP  P21 P21_c01.jpg scan_box=1427,1348,1694,1472 size=700x325
2026-12-02 12:25:17 UTC  CROP  P22 P22_c01.jpg scan_box=1420,1579,1698,1722 size=700x360
2026-12-02 12:25:17 UTC  CROP  P23 P23_c01.jpg scan_box=1416,1718,1710,1838 size=700x286
2026-12-02 12:26:12 UTC  READINGS  places=10 letters=16 seen_sha256=222d76fbb8c0d7fc075ce13c2cddc5eb46284eb5808685f36a325d25e968013f
2026-12-02 12:27:47 UTC  CROP  P19 P19_c02.jpg scan_box=1439,1606,1698,1707 size=700x273
2026-12-02 12:27:47 UTC  CROP  P20 P20_c02.jpg scan_box=1431,1741,1710,1830 size=700x223
2026-12-02 12:27:47 UTC  CROP  P23 P23_c02.jpg scan_box=65,882,235,967 size=700x350
2026-12-02 12:27:48 UTC  CROP  X01 X01_c01.jpg scan_box=596,878,700,976 size=700x660 on=G02
2026-12-02 12:29:04 UTC  CROP  X02 X02_c01.jpg scan_box=554,1364,714,1431 size=700x293 on=G04
2026-12-02 12:29:05 UTC  CROP  X03 X03_c01.jpg scan_box=299,1418,573,1469 size=700x130 on=G04
2026-12-02 12:30:30 UTC  APPLY  places=10 changed=9 page_sha256=c9814ebfc30c96380d9c8662f02bbed0901a24f4bf6097bc8d789f51f41bb309 answers_sha256=e2d5b609fd70dcccc5ed108d65d00ec9f6385a4668e8a696a57b43f08fcc1d4c unknown_commands=0
2026-12-02 12:30:30 UTC  DONE  all conditions hold
2026-12-02 12:59:07 UTC  APPLY  places=10 changed=9 page_sha256=c9814ebfc30c96380d9c8662f02bbed0901a24f4bf6097bc8d789f51f41bb309 answers_sha256=68bbc523882623e490bd2533f7a5bdee03f38eaa131fb4dd2f91b288b078bf6f unknown_commands=0
2026-12-02 12:59:07 UTC  DONE  all conditions hold
2026-12-02 12:59:33 UTC  DONE  all conditions hold
```
