# How the run worked: Q149s_03_149_052

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q149s_03_149_052

Page: cote 149, scan 52. Written by tools/done.py from out/progress.log, 2026-12-02 15:56:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 11 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 8 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:52:16 UTC  PLACES  places=15 pictures=4 his=0 placed_by_map=14
2026-12-02 15:53:01 UTC  CROP  P01 P01_c01.jpg scan_box=884,260,1261,353 size=700x173
2026-12-02 15:53:01 UTC  CROP  P02 P02_c01.jpg scan_box=575,468,869,541 size=700x174
2026-12-02 15:53:01 UTC  CROP  P03 P03_c01.jpg scan_box=590,540,801,645 size=700x348
2026-12-02 15:53:01 UTC  CROP  P04 P04_c01.jpg scan_box=1139,514,1318,584 size=700x274
2026-12-02 15:53:01 UTC  CROP  P05 P05_c01.jpg scan_box=1318,667,1469,761 size=700x436
2026-12-02 15:53:02 UTC  CROP  P06 P06_c01.jpg scan_box=242,830,580,947 size=700x242
2026-12-02 15:53:02 UTC  CROP  P07 P07_c01.jpg scan_box=1059,852,1223,922 size=700x299
2026-12-02 15:53:02 UTC  CROP  P08 P08_c01.jpg scan_box=1206,905,1470,986 size=700x215
2026-12-02 15:53:02 UTC  CROP  P09 P09_c01.jpg scan_box=604,1044,730,1117 size=700x406
2026-12-02 15:53:02 UTC  CROP  P10 P10_c01.jpg scan_box=921,1035,1027,1138 size=700x680
2026-12-02 15:53:02 UTC  CROP  P11 P11_c01.jpg scan_box=387,1382,682,1508 size=700x299
2026-12-02 15:53:03 UTC  CROP  P12 P12_c01.jpg scan_box=1305,1479,1404,1554 size=700x530
2026-12-02 15:53:03 UTC  CROP  P13 P13_c01.jpg scan_box=1231,1641,1530,1728 size=700x204
2026-12-02 15:53:03 UTC  CROP  P14 P14_c01.jpg scan_box=1401,1763,1528,1858 size=700x524
2026-12-02 15:54:34 UTC  READINGS  places=15 letters=29 seen_sha256=485ea0d0c5ec588bee44ae284ed8805d7c681b274f299a062892d985ad616f49
2026-12-02 15:55:15 UTC  CROP  X01 X01_c01.jpg scan_box=1364,784,1530,890 size=700x447 on=G02
2026-12-02 15:55:15 UTC  CROP  X02 X02_c01.jpg scan_box=645,1163,744,1241 size=700x552 on=G02
2026-12-02 15:55:15 UTC  CROP  P12 P12_c02.jpg scan_box=991,1475,1298,1555 size=700x182
2026-12-02 15:56:57 UTC  APPLY  places=15 changed=8 page_sha256=32930254aede0935d40016aeb3b8dbb07d5c54f7b9c79d211080e587c3bc285a answers_sha256=180467ca98035fbaf769bd89e782333fb8e4da50cf512ede5fa1a4b477212ebd unknown_commands=0
2026-12-02 15:56:57 UTC  DONE  all conditions hold
```
