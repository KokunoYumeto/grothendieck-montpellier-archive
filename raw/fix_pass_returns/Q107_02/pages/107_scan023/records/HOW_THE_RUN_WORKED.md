# How the run worked: Q107_02_107_023

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q107_02_107_023

Page: cote 107, scan 23. Written by tools/done.py from out/progress.log, 2026-12-02 13:03:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 5 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 1 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:41:46 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=8
2026-12-02 12:43:24 UTC  CROP  P01 P01_c01.jpg scan_box=1125,73,1213,153 size=700x636
2026-12-02 12:43:24 UTC  CROP  P02 P02_c01.jpg scan_box=924,137,1166,313 size=700x509
2026-12-02 12:43:24 UTC  CROP  P02 P02_c02.jpg scan_box=897,323,1173,509 size=700x472
2026-12-02 12:43:24 UTC  CROP  P02 P02_c03.jpg scan_box=836,509,1216,676 size=700x308 on=page.jpg
2026-12-02 12:43:25 UTC  CROP  P05 P05_c01.jpg scan_box=1424,236,1913,324 size=700x126
2026-12-02 12:43:25 UTC  CROP  P07 P07_c01.jpg scan_box=1601,770,2070,896 size=700x188
2026-12-02 12:43:25 UTC  CROP  P07 P07_c02.jpg scan_box=354,639,1065,977 size=700x333
2026-12-02 12:43:25 UTC  CROP  P08 P08_c01.jpg scan_box=1049,1071,1571,1431 size=700x483
2026-12-02 12:43:25 UTC  CROP  P09 P09_c01.jpg scan_box=127,1483,686,1924 size=700x552
2026-12-02 12:43:25 UTC  CROP  P09 P09_c02.jpg scan_box=752,1759,1408,2357 size=700x638
2026-12-02 12:43:26 UTC  CROP  P09 P09_c03.jpg scan_box=1541,2192,2203,2546 size=700x374
2026-12-02 12:43:26 UTC  CROP  P09 P09_c04.jpg scan_box=1463,2623,2219,2946 size=700x299
2026-12-02 12:43:26 UTC  CROP  P10 P10_c01.jpg scan_box=934,2070,1246,2355 size=700x639
2026-12-02 12:43:26 UTC  CROP  P11 P11_c01.jpg scan_box=392,2587,507,2681 size=700x572 on=M01
2026-12-02 12:43:27 UTC  CROP  P12 P12_c01.jpg scan_box=705,2467,1008,2702 size=700x543 on=M01
2026-12-02 12:45:28 UTC  READINGS  places=11 letters=20 seen_sha256=e3e31c1d5e990d1343c96e71a56ed8658e32ab9f08f85ac8d4f241c2a4554f48
2026-12-02 12:47:44 UTC  CROP  P07 P07_c03.jpg scan_box=1389,828,1613,987 size=700x497
2026-12-02 12:47:44 UTC  CROP  P11 P11_c02.jpg scan_box=1207,772,1754,900 size=700x164 on=G02
2026-12-02 12:51:07 UTC  APPLY  places=11 changed=8 page_sha256=9ff7908208b8dcc08e800314ed7d9dfde584e977509173b14af03316e133c9e0 answers_sha256=e9bedcf3b29358391b9c1d0788ccba95233eceee2eb1de0881a28fd5010c8c47 unknown_commands=0
2026-12-02 12:51:07 UTC  DONE  all conditions hold
2026-12-02 13:03:16 UTC  DONE  all conditions hold
```
