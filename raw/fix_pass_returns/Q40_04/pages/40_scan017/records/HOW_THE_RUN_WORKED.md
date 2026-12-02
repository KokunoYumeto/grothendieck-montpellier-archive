# How the run worked: Q40_04_40_017

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q40_04_40_017

Page: cote 40, scan 17. Written by tools/done.py from out/progress.log, 2026-12-02 12:09:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 7 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| PLAIN | 2 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 15 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:24:40 UTC  PLACES  places=21 pictures=6 his=0 placed_by_map=26
2026-12-02 11:25:58 UTC  CROP  P01 P01_c01.jpg scan_box=225,118,311,186 size=700x553
2026-12-02 11:25:58 UTC  CROP  P01 P01_c02.jpg scan_box=546,124,650,182 size=700x390
2026-12-02 11:25:58 UTC  CROP  P03 P03_c01.jpg scan_box=641,180,885,265 size=700x244
2026-12-02 11:25:58 UTC  CROP  P04 P04_c01.jpg scan_box=918,197,1163,261 size=700x183
2026-12-02 11:25:58 UTC  CROP  P05 P05_c01.jpg scan_box=521,369,725,450 size=700x278
2026-12-02 11:25:59 UTC  CROP  P06 P06_c01.jpg scan_box=911,393,1036,451 size=700x325
2026-12-02 11:25:59 UTC  CROP  P08 P08_c01.jpg scan_box=748,469,1086,551 size=700x170
2026-12-02 11:25:59 UTC  CROP  P10 P10_c01.jpg scan_box=258,662,505,722 size=700x170
2026-12-02 11:25:59 UTC  CROP  P11 P11_c01.jpg scan_box=1213,636,1282,708 size=671x700
2026-12-02 11:25:59 UTC  CROP  P13 P13_c01.jpg scan_box=830,800,1323,873 size=700x104
2026-12-02 11:25:59 UTC  CROP  P14 P14_c01.jpg scan_box=1329,1032,1433,1110 size=700x525
2026-12-02 11:26:27 UTC  CROP  P15 P15_c01.jpg scan_box=729,1203,856,1286 size=700x457
2026-12-02 11:26:27 UTC  CROP  P16 P16_c01.jpg scan_box=927,1212,1001,1291 size=656x700
2026-12-02 11:26:27 UTC  CROP  P17 P17_c01.jpg scan_box=497,1394,680,1474 size=700x306
2026-12-02 11:26:27 UTC  CROP  P19 P19_c01.jpg scan_box=1502,1464,1712,1548 size=700x280
2026-12-02 11:26:27 UTC  CROP  P20 P20_c01.jpg scan_box=681,1528,799,1608 size=700x475
2026-12-02 11:26:28 UTC  CROP  P21 P21_c01.jpg scan_box=471,1667,556,1741 size=700x609
2026-12-02 11:26:28 UTC  CROP  P22 P22_c01.jpg scan_box=405,1749,918,1833 size=700x115
2026-12-02 11:26:28 UTC  CROP  P23 P23_c01.jpg scan_box=487,1892,585,1983 size=700x650
2026-12-02 11:26:28 UTC  CROP  P24 P24_c01.jpg scan_box=360,2066,704,2161 size=700x193
2026-12-02 11:26:28 UTC  CROP  P25 P25_c01.jpg scan_box=1052,2052,1454,2152 size=700x174
2026-12-02 11:26:28 UTC  CROP  P26 P26_c01.jpg scan_box=709,2123,1357,2198 size=700x81
2026-12-02 11:27:47 UTC  READINGS  places=21 letters=40 seen_sha256=a86bd7d030c4669129f3d125f867c24b08966b0d0b02b5f54709c8aff144a9e4
2026-12-02 11:29:14 UTC  CROP  P26 P26_c02.jpg scan_box=1043,2137,1345,2191 size=700x125
2026-12-02 11:29:14 UTC  CROP  P01 P01_c03.jpg scan_box=912,1106,995,1171 size=700x548 on=G03
2026-12-02 11:31:44 UTC  APPLY  places=21 changed=10 page_sha256=75f156a0a0725d62adaf0ba14a3ab1c029a93c5daa7c133c749e3b22c817f99c answers_sha256=98181365dba42d99a608831617b26b9f693beab0d6647e5b66b2e56d6c48fc52 unknown_commands=0
2026-12-02 11:31:44 UTC  DONE  all conditions hold
2026-12-02 12:06:50 UTC  DONE  all conditions hold
2026-12-02 12:09:01 UTC  DONE  all conditions hold
```
