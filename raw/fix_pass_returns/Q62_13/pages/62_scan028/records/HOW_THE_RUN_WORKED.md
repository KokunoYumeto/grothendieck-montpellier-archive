# How the run worked: Q62_13_62_028

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q62_13_62_028

Page: cote 62, scan 28. Written by tools/done.py from out/progress.log, 2026-12-02 13:11:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 7 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 10 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:36:01 UTC  PLACES  places=17 pictures=6 his=0 placed_by_map=23
2026-12-02 12:38:16 UTC  CROP  P03 P03_c01.jpg scan_box=326,277,491,365 size=700x373
2026-12-02 12:38:16 UTC  CROP  P04 P04_c01.jpg scan_box=178,379,488,594 size=700x485
2026-12-02 12:38:16 UTC  CROP  P05 P05_c01.jpg scan_box=227,728,330,798 size=700x476
2026-12-02 12:38:17 UTC  CROP  P06 P06_c01.jpg scan_box=1184,729,1272,803 size=700x589
2026-12-02 12:38:17 UTC  CROP  P07 P07_c01.jpg scan_box=154,934,539,1139 size=700x373
2026-12-02 12:38:17 UTC  CROP  P09 P09_c01.jpg scan_box=289,1167,619,1242 size=700x159
2026-12-02 12:38:17 UTC  CROP  P10 P10_c01.jpg scan_box=399,1236,660,1297 size=700x164
2026-12-02 12:38:17 UTC  CROP  P13 P13_c01.jpg scan_box=183,1568,371,1628 size=700x223
2026-12-02 12:38:18 UTC  CROP  P14 P14_c01.jpg scan_box=614,1553,701,1628 size=700x603
2026-12-02 12:38:18 UTC  CROP  P15 P15_c01.jpg scan_box=983,1237,1209,1386 size=700x462
2026-12-02 12:38:18 UTC  CROP  P15 P15_c02.jpg scan_box=1195,1238,1421,1384 size=700x452
2026-12-02 12:38:18 UTC  CROP  P16 P16_c01.jpg scan_box=861,1411,1397,1595 size=700x240 on=G04
2026-12-02 12:38:19 UTC  CROP  P17 P17_c01.jpg scan_box=687,1799,800,1874 size=700x465
2026-12-02 12:38:19 UTC  CROP  P18 P18_c01.jpg scan_box=819,1789,900,1878 size=637x700
2026-12-02 12:38:19 UTC  CROP  P19 P19_c01.jpg scan_box=259,1884,393,1960 size=700x397
2026-12-02 12:38:19 UTC  CROP  P21 P21_c01.jpg scan_box=256,2045,650,2132 size=700x155
2026-12-02 12:38:20 UTC  CROP  P23 P23_c01.jpg scan_box=1371,2017,1673,2128 size=700x257 on=page.jpg
2026-12-02 12:38:20 UTC  CROP  P24 P24_c01.jpg scan_box=1360,590,1669,937 size=623x700 on=page.jpg
2026-12-02 12:39:39 UTC  CROP  P14 P14_c02.jpg scan_box=672,1553,739,1624 size=661x700
2026-12-02 12:39:39 UTC  CROP  P04 P04_c02.jpg scan_box=788,425,1365,522 size=700x118
2026-12-02 12:39:39 UTC  CROP  P24 P24_c02.jpg scan_box=1379,612,1615,780 size=700x498 on=page.jpg
2026-12-02 12:41:04 UTC  READINGS  places=17 letters=33 seen_sha256=ea12b87780632a53fe318d2a92c907c8afbcd56bb6261c847577b7839ea0caa0
2026-12-02 12:43:34 UTC  CROP  P13 P13_c02.jpg scan_box=323,62,500,138 size=700x301 on=G01
2026-12-02 12:43:34 UTC  CROP  P22 P22_c01.jpg scan_box=674,2035,810,2130 size=700x489 on=G06
2026-12-02 12:43:35 UTC  CROP  P20 P20_c01.jpg scan_box=328,1966,1020,2057 size=700x92 on=G06
2026-12-02 12:45:33 UTC  APPLY  places=17 changed=11 page_sha256=3518778dd3dac3b1c1de678400037a1fbaa4d9878bd9d57d3e9f17bc6f6f16d8 answers_sha256=75fe462a5f6b490812c5d0de8c88baad79e4c15d0da18ccb94ad84e3d20cc2bc unknown_commands=0
2026-12-02 12:45:33 UTC  DONE  all conditions hold
2026-12-02 12:47:41 UTC  DONE  all conditions hold
2026-12-02 13:07:41 UTC  APPLY  places=17 changed=11 page_sha256=3518778dd3dac3b1c1de678400037a1fbaa4d9878bd9d57d3e9f17bc6f6f16d8 answers_sha256=0d9b64517099f0ca4b7e2324025462ab34a392df1de26e24776a4ec04f7e64c7 unknown_commands=0
2026-12-02 13:07:41 UTC  DONE  all conditions hold
2026-12-02 13:11:24 UTC  DONE  all conditions hold
```
