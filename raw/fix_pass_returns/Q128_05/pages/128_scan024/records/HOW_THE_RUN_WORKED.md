# How the run worked: Q128_05_128_024

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q128_05_128_024

Page: cote 128, scan 24. Written by tools/done.py from out/progress.log, 2026-12-02 12:10:23 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| PLAIN | 1 |
| SENSE | 3 |
| SKELETON | 1 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 14 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 14 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:36:52 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=24
2026-12-02 11:37:59 UTC  CROP  P01 P01_c01.jpg scan_box=615,75,684,151 size=636x700
2026-12-02 11:37:59 UTC  CROP  P02 P02_c01.jpg scan_box=954,88,1008,164 size=497x700
2026-12-02 11:37:59 UTC  CROP  P03 P03_c01.jpg scan_box=1117,81,1190,156 size=681x700
2026-12-02 11:38:00 UTC  CROP  P04 P04_c01.jpg scan_box=1482,99,1605,175 size=700x433
2026-12-02 11:38:00 UTC  CROP  P05 P05_c01.jpg scan_box=1012,186,1070,251 size=625x700
2026-12-02 11:38:00 UTC  CROP  P06 P06_c01.jpg scan_box=1169,213,1288,296 size=700x488
2026-12-02 11:38:00 UTC  CROP  P07 P07_c01.jpg scan_box=837,323,1003,394 size=700x299
2026-12-02 11:38:00 UTC  CROP  P08 P08_c01.jpg scan_box=896,419,1107,491 size=700x239
2026-12-02 11:38:00 UTC  CROP  P09 P09_c01.jpg scan_box=1105,545,1223,615 size=700x415
2026-12-02 11:38:01 UTC  CROP  P10 P10_c01.jpg scan_box=1240,597,1370,647 size=700x269
2026-12-02 11:38:01 UTC  CROP  P11 P11_c01.jpg scan_box=356,904,442,976 size=700x586
2026-12-02 11:38:01 UTC  CROP  P16 P16_c01.jpg scan_box=729,1278,889,1336 size=700x254
2026-12-02 11:38:01 UTC  CROP  P18 P18_c01.jpg scan_box=1256,1422,1638,1492 size=700x128
2026-12-02 11:38:01 UTC  CROP  P20 P20_c01.jpg scan_box=699,1619,910,1674 size=700x182
2026-12-02 11:38:01 UTC  CROP  P21 P21_c01.jpg scan_box=1363,1619,1460,1670 size=700x368
2026-12-02 11:38:02 UTC  CROP  P23 P23_c01.jpg scan_box=494,1952,859,2021 size=700x132
2026-12-02 11:38:02 UTC  CROP  P24 P24_c01.jpg scan_box=523,2034,622,2100 size=700x467
2026-12-02 11:39:04 UTC  READINGS  places=18 letters=35 seen_sha256=5369bf88ba3e355a3725c2bf672c5d3ce325a07405c90229085e6828cd8845b3
2026-12-02 11:40:42 UTC  CROP  P16 P16_c02.jpg scan_box=789,1289,870,1331 size=700x363
2026-12-02 11:40:43 UTC  CROP  P18 P18_c02.jpg scan_box=1256,1429,1323,1483 size=700x564
2026-12-02 11:40:43 UTC  CROP  X01 X01_c01.jpg scan_box=1383,603,1490,666 size=700x412 on=G02
2026-12-02 11:42:49 UTC  APPLY  places=18 changed=3 page_sha256=109beb8000391531cd6fb308e166938c48631de45ce4bd1235d7d026274920dc answers_sha256=5ba476640744dc6fbddf2217d93618f9eb2aa33726e97342465158ef9589c094 unknown_commands=0
2026-12-02 11:42:49 UTC  DONE  all conditions hold
2026-12-02 12:10:23 UTC  DONE  all conditions hold
```
