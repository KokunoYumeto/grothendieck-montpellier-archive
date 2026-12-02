# How the run worked: Q137_01_137_046

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q137_01_137_046

Page: cote 137, scan 46. Written by tools/done.py from out/progress.log, 2026-12-02 09:05:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 8 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 5 |
| open | 12 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 1 |
| SKELETON | 7 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 11 |
| low | 3 |
| medium | 10 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| kept, on a close-up | 7 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:33:01 UTC  PLACES  places=24 pictures=8 his=0 placed_by_map=20
2026-12-02 08:33:45 UTC  CROP  P01 P01_c01.jpg scan_box=339,106,915,211 size=700x128
2026-12-02 08:33:45 UTC  CROP  P02 P02_c01.jpg scan_box=259,209,495,323 size=700x338
2026-12-02 08:33:45 UTC  CROP  P03 P03_c01.jpg scan_box=553,207,759,305 size=700x333
2026-12-02 08:33:45 UTC  CROP  P04 P04_c01.jpg scan_box=500,337,648,451 size=700x539
2026-12-02 08:33:45 UTC  CROP  P05 P05_c01.jpg scan_box=531,283,891,454 size=700x332
2026-12-02 08:33:45 UTC  CROP  P06 P06_c01.jpg scan_box=928,349,1177,481 size=700x371
2026-12-02 08:33:46 UTC  CROP  P08 P08_c01.jpg scan_box=1195,283,1432,443 size=700x473 on=G01
2026-12-02 08:33:46 UTC  CROP  P09 P09_c01.jpg scan_box=1204,273,1433,447 size=700x532
2026-12-02 08:33:46 UTC  CROP  P10 P10_c01.jpg scan_box=538,471,939,591 size=700x209 on=G01
2026-12-02 08:33:46 UTC  CROP  P10 P10_c02.jpg scan_box=1043,461,1406,585 size=700x239 on=G01
2026-12-02 08:33:46 UTC  CROP  P11 P11_c01.jpg scan_box=249,595,729,700 size=700x153
2026-12-02 08:33:46 UTC  CROP  P12 P12_c01.jpg scan_box=928,625,1035,717 size=700x602
2026-12-02 08:33:46 UTC  CROP  P13 P13_c01.jpg scan_box=1137,639,1252,729 size=700x548
2026-12-02 08:33:47 UTC  CROP  P18 P18_c01.jpg scan_box=508,1023,1047,1203 size=700x234 on=G03
2026-12-02 08:33:47 UTC  CROP  P18 P18_c02.jpg scan_box=561,1259,1065,1403 size=700x200 on=G03
2026-12-02 08:33:47 UTC  CROP  P19 P19_c01.jpg scan_box=516,1439,997,1649 size=700x306 on=M02
2026-12-02 08:33:47 UTC  CROP  P19 P19_c02.jpg scan_box=521,1624,1000,1833 size=700x305 on=M02
2026-12-02 08:33:47 UTC  CROP  P21 P21_c01.jpg scan_box=649,1829,839,1889 size=700x221
2026-12-02 08:33:47 UTC  CROP  P22 P22_c01.jpg scan_box=641,2055,950,2133 size=700x177
2026-12-02 08:33:48 UTC  CROP  P23 P23_c01.jpg scan_box=23,747,262,1131 size=436x700
2026-12-02 08:33:48 UTC  CROP  P24 P24_c01.jpg scan_box=18,32,267,288 size=681x700 on=G01
2026-12-02 08:33:48 UTC  CROP  P25 P25_c01.jpg scan_box=49,290,383,430 size=700x293 on=G01
2026-12-02 08:33:48 UTC  CROP  P26 P26_c01.jpg scan_box=36,1437,500,1679 size=700x365 on=G04
2026-12-02 08:33:48 UTC  CROP  P27 P27_c01.jpg scan_box=26,1755,337,2030 size=700x619 on=G05
2026-12-02 08:34:48 UTC  READINGS  places=24 letters=48 seen_sha256=25fc79c1f7947846a825a2170551026f168b1e185a9f761a4dc1d9cef6937202
2026-12-02 08:35:18 UTC  CROP  P23 P23_c02.jpg scan_box=14,32,281,309 size=675x700 on=G01
2026-12-02 08:35:18 UTC  CROP  P24 P24_c02.jpg scan_box=29,290,384,432 size=700x280 on=G01
2026-12-02 08:35:19 UTC  CROP  P25 P25_c02.jpg scan_box=22,440,293,600 size=700x413 on=G01
2026-12-02 08:35:19 UTC  CROP  P26 P26_c02.jpg scan_box=21,749,263,1140 size=433x700 on=M01
2026-12-02 08:35:19 UTC  CROP  P27 P27_c02.jpg scan_box=38,1649,487,1819 size=700x265 on=G04
2026-12-02 08:35:19 UTC  CROP  X01 X01_c01.jpg scan_box=1033,752,1125,828 size=700x578 on=G02
2026-12-02 08:35:19 UTC  CROP  X02 X02_c01.jpg scan_box=1206,729,1332,807 size=700x433 on=G02
2026-12-02 08:35:20 UTC  CROP  P15 P15_c01.jpg scan_box=715,749,1026,834 size=700x191 on=G02
2026-12-02 08:37:52 UTC  APPLY-STOPPED  row P11: the choice is open, so the reading is a doubt mark \unsure{a|b} with the readings the ink allows, the favoured first; it is '\deleted{Il est immédiat \illegible{1}.}'.
2026-12-02 08:38:12 UTC  APPLY  places=24 changed=17 page_sha256=8bae8f03fab6067b7f67619690037a1e6e1c2c224e2ab7d31fc990369fec928b answers_sha256=ad68c863cd6e4fbd80a32059a5ae8cf418f03dcde48c9ec8af53db366beea3e2 unknown_commands=0
2026-12-02 08:38:13 UTC  DONE  all conditions hold
2026-12-02 09:05:45 UTC  DONE  all conditions hold
```
