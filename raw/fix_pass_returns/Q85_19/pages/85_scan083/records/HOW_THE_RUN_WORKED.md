# How the run worked: Q85_19_85_083

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q85_19_85_083

Page: cote 85, scan 83. Written by tools/done.py from out/progress.log, 2026-12-02 12:07:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 7 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 6 |
| SENSE | 3 |
| SKELETON | 3 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 12 |
| low | 4 |
| medium | 8 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 14 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:42:32 UTC  PLACES  places=24 pictures=6 his=0 placed_by_map=35
2026-12-02 11:46:35 UTC  CROP  P02 P02_c01.jpg scan_box=1278,88,1473,178 size=700x323
2026-12-02 11:46:35 UTC  CROP  P03 P03_c01.jpg scan_box=627,165,832,250 size=700x290
2026-12-02 11:46:36 UTC  CROP  P04 P04_c01.jpg scan_box=436,226,505,320 size=514x700
2026-12-02 11:46:36 UTC  CROP  P07 P07_c01.jpg scan_box=613,390,850,474 size=700x248
2026-12-02 11:46:36 UTC  CROP  P07 P07_c02.jpg scan_box=1202,411,1404,483 size=700x250
2026-12-02 11:46:36 UTC  CROP  P08 P08_c01.jpg scan_box=461,475,639,550 size=700x295
2026-12-02 11:46:37 UTC  CROP  P09 P09_c01.jpg scan_box=665,462,834,550 size=700x364
2026-12-02 11:46:37 UTC  CROP  P10 P10_c01.jpg scan_box=1302,477,1543,561 size=700x244
2026-12-02 11:46:37 UTC  CROP  P11 P11_c01.jpg scan_box=635,536,870,621 size=700x253
2026-12-02 11:46:37 UTC  CROP  P12 P12_c01.jpg scan_box=410,632,764,727 size=700x188
2026-12-02 11:46:38 UTC  CROP  P13 P13_c01.jpg scan_box=553,693,883,879 size=700x395
2026-12-02 11:46:38 UTC  CROP  P16 P16_c01.jpg scan_box=1216,778,1399,947 size=700x646
2026-12-02 11:46:38 UTC  CROP  P16 P16_c02.jpg scan_box=1387,859,1599,953 size=700x310
2026-12-02 11:46:39 UTC  CROP  P17 P17_c01.jpg scan_box=284,974,379,1049 size=700x553
2026-12-02 11:46:39 UTC  CROP  P18 P18_c01.jpg scan_box=516,969,630,1048 size=700x485
2026-12-02 11:46:39 UTC  CROP  P19 P19_c01.jpg scan_box=651,937,830,1048 size=700x434
2026-12-02 11:46:39 UTC  CROP  P20 P20_c01.jpg scan_box=539,1139,892,1339 size=700x397
2026-12-02 11:46:40 UTC  CROP  P20 P20_c02.jpg scan_box=872,1051,1201,1428 size=611x700
2026-12-02 11:46:40 UTC  CROP  P21 P21_c01.jpg scan_box=801,1412,1130,1521 size=700x232
2026-12-02 11:46:40 UTC  CROP  P26 P26_c01.jpg scan_box=1204,1690,1663,1875 size=700x282
2026-12-02 11:46:41 UTC  CROP  P27 P27_c01.jpg scan_box=249,1836,512,1912 size=700x202
2026-12-02 11:46:41 UTC  CROP  P28 P28_c01.jpg scan_box=261,2068,369,2146 size=700x506
2026-12-02 11:46:41 UTC  CROP  P29 P29_c01.jpg scan_box=659,2065,912,2148 size=700x230
2026-12-02 11:46:41 UTC  CROP  P31 P31_c01.jpg scan_box=290,2171,447,2243 size=700x321
2026-12-02 11:46:42 UTC  CROP  P32 P32_c01.jpg scan_box=440,2157,622,2242 size=700x327
2026-12-02 11:46:42 UTC  CROP  P35 P35_c01.jpg scan_box=984,2229,1488,2324 size=700x132
2026-12-02 11:46:42 UTC  CROP  P36 P36_c01.jpg scan_box=34,385,396,536 size=700x292 on=G02
2026-12-02 11:46:42 UTC  CROP  P37 P37_c01.jpg scan_box=26,533,241,604 size=700x231 on=G02
2026-12-02 11:52:34 UTC  READINGS  places=24 letters=47 seen_sha256=f23e2a23736d2319c296c1514261757e3b413d01db6d845759a447407c783d4d
2026-12-02 11:58:22 UTC  CROP  P03 P03_c02.jpg scan_box=1590,111,1643,171 size=618x700
2026-12-02 11:58:23 UTC  CROP  X01 X01_c01.jpg scan_box=438,2167,529,2236 size=700x531 on=G06
2026-12-02 12:05:21 UTC  APPLY  places=24 changed=11 page_sha256=86ff0daa79b33223f311559e9d8c01465f23e41c85b69aa45257b45857e93265 answers_sha256=d0be28446457069fccb67f034dcb3ce889d980f8e125dde46abe0cfb2c83f6e7 unknown_commands=0
2026-12-02 12:05:22 UTC  DONE  all conditions hold
2026-12-02 12:07:28 UTC  DONE  all conditions hold
```
