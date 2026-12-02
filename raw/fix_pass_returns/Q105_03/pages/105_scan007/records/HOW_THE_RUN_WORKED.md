# How the run worked: Q105_03_105_007

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q105_03_105_007

Page: cote 105, scan 7. Written by tools/done.py from out/progress.log, 2026-12-02 12:06:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 2 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 17 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:41:58 UTC  PLACES  places=21 pictures=7 his=0 placed_by_map=23
2026-12-02 11:43:54 UTC  CROP  P01 P01_c01.jpg scan_box=320,105,383,177 size=612x700
2026-12-02 11:43:54 UTC  CROP  P02 P02_c01.jpg scan_box=360,97,768,170 size=700x125
2026-12-02 11:43:55 UTC  CROP  P03 P03_c01.jpg scan_box=898,56,1059,232 size=640x700
2026-12-02 11:43:55 UTC  CROP  P04 P04_c01.jpg scan_box=730,310,855,433 size=700x689
2026-12-02 11:43:55 UTC  CROP  P04 P04_c02.jpg scan_box=723,443,1120,557 size=700x201
2026-12-02 11:43:55 UTC  CROP  P05 P05_c01.jpg scan_box=1110,681,1314,769 size=700x302
2026-12-02 11:43:55 UTC  CROP  P06 P06_c01.jpg scan_box=262,766,341,842 size=700x673
2026-12-02 11:43:56 UTC  CROP  P07 P07_c01.jpg scan_box=1030,727,1114,811 size=700x700
2026-12-02 11:43:56 UTC  CROP  P08 P08_c01.jpg scan_box=399,1010,515,1088 size=700x471
2026-12-02 11:43:56 UTC  CROP  P09 P09_c01.jpg scan_box=1166,990,1265,1066 size=700x537
2026-12-02 11:43:56 UTC  CROP  P10 P10_c01.jpg scan_box=799,1157,943,1254 size=700x472
2026-12-02 11:43:56 UTC  CROP  P12 P12_c01.jpg scan_box=348,1293,859,1426 size=700x182
2026-12-02 11:43:56 UTC  CROP  P13 P13_c01.jpg scan_box=512,1504,695,1565 size=700x233
2026-12-02 11:43:57 UTC  CROP  P14 P14_c01.jpg scan_box=958,1496,1165,1579 size=700x281
2026-12-02 11:43:57 UTC  CROP  P16 P16_c01.jpg scan_box=640,1588,1021,1717 size=700x237
2026-12-02 11:43:58 UTC  CROP  P16 P16_c02.jpg scan_box=1192,1618,1510,1748 size=700x286
2026-12-02 11:43:58 UTC  CROP  P17 P17_c01.jpg scan_box=531,1727,746,1824 size=700x316
2026-12-02 11:43:58 UTC  CROP  P19 P19_c01.jpg scan_box=251,1891,355,2003 size=650x700 on=G06
2026-12-02 11:43:59 UTC  CROP  P20 P20_c01.jpg scan_box=1290,1830,1438,1921 size=700x430
2026-12-02 11:43:59 UTC  CROP  P21 P21_c01.jpg scan_box=354,1888,458,2004 size=628x700
2026-12-02 11:43:59 UTC  CROP  P22 P22_c01.jpg scan_box=428,1932,531,2006 size=700x503
2026-12-02 11:43:59 UTC  CROP  P23 P23_c01.jpg scan_box=1009,1923,1116,1991 size=700x445
2026-12-02 11:44:00 UTC  CROP  P24 P24_c01.jpg scan_box=178,1931,308,2098 size=545x700 on=page.jpg
2026-12-02 11:45:12 UTC  CROP  P03 P03_c02.jpg scan_box=813,159,939,226 size=700x372
2026-12-02 11:45:12 UTC  CROP  P16 P16_c03.jpg scan_box=1002,1588,1195,1718 size=700x472
2026-12-02 11:46:02 UTC  READINGS  places=21 letters=41 seen_sha256=db296559adf283cc132c6dd2653fdb213d9a2d22f61a11ab1c072bf3a07681a4
2026-12-02 11:48:22 UTC  CROP  X01 X01_c01.jpg scan_box=249,685,357,787 size=700x661 on=G02
2026-12-02 11:48:22 UTC  CROP  X02 X02_c01.jpg scan_box=608,599,728,687 size=700x513 on=G02
2026-12-02 11:50:36 UTC  APPLY  places=21 changed=11 page_sha256=9789d4fb626133f8208c13665dae7574781203a4b001cddaff2794cbd38d473d answers_sha256=ea37c3a1523c771d25498500626fa0575034461b59f32bafea2402d2fd8dd838 unknown_commands=0
2026-12-02 11:50:36 UTC  DONE  all conditions hold
2026-12-02 12:06:14 UTC  DONE  all conditions hold
```
