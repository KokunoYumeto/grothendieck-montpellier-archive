# How the run worked: Q64_06_64_155

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_06_64_155

Page: cote 64, scan 155. Written by tools/done.py from out/progress.log, 2026-12-02 09:29:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 33 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 37 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

33 places listed.

| by choice | places |
|---|---|
| a letter | 17 |
| mine | 7 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 5 |
| PLAIN | 1 |
| SENSE | 2 |
| SKELETON | 6 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 22 |
| low | 3 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 16 |
| changed, without a close-up | 1 |
| kept, on a close-up | 17 |
| kept, without a close-up | 2 |

Changed without a close-up: P34 (none (G04 x0.73)).

## The log

```
2026-12-02 08:58:24 UTC  PLACES  places=33 pictures=8 his=0 placed_by_map=52
2026-12-02 08:59:24 UTC  CROP  P03 P03_c01.jpg scan_box=727,128,1051,214 size=700x186
2026-12-02 08:59:24 UTC  CROP  P06 P06_c01.jpg scan_box=922,203,1094,283 size=700x326 on=G01
2026-12-02 08:59:24 UTC  CROP  P07 P07_c01.jpg scan_box=486,478,768,538 size=700x149
2026-12-02 08:59:24 UTC  CROP  P08 P08_c01.jpg scan_box=933,462,992,527 size=635x700
2026-12-02 08:59:24 UTC  CROP  P09 P09_c01.jpg scan_box=280,559,341,624 size=657x700
2026-12-02 08:59:24 UTC  CROP  P10 P10_c01.jpg scan_box=341,550,481,633 size=700x415
2026-12-02 08:59:24 UTC  CROP  P12 P12_c01.jpg scan_box=1015,543,1444,612 size=700x113
2026-12-02 08:59:25 UTC  CROP  P13 P13_c01.jpg scan_box=1328,588,1464,646 size=700x299
2026-12-02 08:59:25 UTC  CROP  P15 P15_c01.jpg scan_box=336,646,459,710 size=700x364
2026-12-02 08:59:25 UTC  CROP  P16 P16_c01.jpg scan_box=577,638,721,702 size=700x311
2026-12-02 08:59:25 UTC  CROP  P17 P17_c01.jpg scan_box=1193,639,1337,699 size=700x292
2026-12-02 08:59:25 UTC  CROP  P18 P18_c01.jpg scan_box=261,735,402,794 size=700x293
2026-12-02 08:59:25 UTC  CROP  P19 P19_c01.jpg scan_box=508,677,652,783 size=700x515
2026-12-02 08:59:26 UTC  CROP  P23 P23_c01.jpg scan_box=734,925,906,999 size=700x301
2026-12-02 08:59:26 UTC  CROP  P24 P24_c01.jpg scan_box=1338,919,1576,999 size=700x235
2026-12-02 08:59:26 UTC  CROP  P30 P30_c01.jpg scan_box=511,1255,843,1323 size=700x143
2026-12-02 08:59:26 UTC  CROP  P33 P33_c01.jpg scan_box=1337,1307,1606,1377 size=700x182
2026-12-02 08:59:26 UTC  CROP  P35 P35_c01.jpg scan_box=554,1433,941,1515 size=700x148
2026-12-02 08:59:51 UTC  CROP  P06 P06_c02.jpg scan_box=970,404,1171,471 size=700x233
2026-12-02 08:59:51 UTC  CROP  P36 P36_c01.jpg scan_box=563,1505,690,1580 size=700x413
2026-12-02 08:59:51 UTC  CROP  P38 P38_c01.jpg scan_box=331,1593,513,1677 size=700x323
2026-12-02 08:59:51 UTC  CROP  P39 P39_c01.jpg scan_box=777,1628,889,1728 size=700x625
2026-12-02 08:59:51 UTC  CROP  P40 P40_c01.jpg scan_box=920,1622,1401,1709 size=700x127
2026-12-02 08:59:51 UTC  CROP  P41 P41_c01.jpg scan_box=443,1734,705,1804 size=700x187
2026-12-02 08:59:52 UTC  CROP  P44 P44_c01.jpg scan_box=342,1818,427,1875 size=700x469
2026-12-02 08:59:52 UTC  CROP  P46 P46_c01.jpg scan_box=1208,1765,1368,1842 size=700x337
2026-12-02 08:59:52 UTC  CROP  P49 P49_c01.jpg scan_box=437,2057,943,2169 size=700x155
2026-12-02 08:59:52 UTC  CROP  P52 P52_c01.jpg scan_box=860,2206,1222,2280 size=700x143
2026-12-02 08:59:52 UTC  CROP  P52 P52_c02.jpg scan_box=1078,2275,1608,2343 size=700x90
2026-12-02 08:59:52 UTC  CROP  P53 P53_c01.jpg scan_box=11,95,255,443 size=491x700 on=page.jpg
2026-12-02 08:59:53 UTC  CROP  P54 P54_c01.jpg scan_box=13,590,258,828 size=700x680 on=G02
2026-12-02 08:59:53 UTC  CROP  P56 P56_c01.jpg scan_box=2,1409,381,1763 size=700x654 on=G04
2026-12-02 08:59:53 UTC  CROP  P56 P56_c02.jpg scan_box=15,1202,351,1492 size=700x604 on=G04
2026-12-02 09:01:00 UTC  CROP  P53 P53_c02.jpg scan_box=3,87,267,527 size=420x700 on=page.jpg
2026-12-02 09:01:00 UTC  CROP  P52 P52_c03.jpg scan_box=1014,2191,1288,2271 size=700x204
2026-12-02 09:01:00 UTC  CROP  X01 X01_c01.jpg scan_box=1365,1441,1656,1543 size=700x245 on=G04
2026-12-02 09:01:00 UTC  CROP  X02 X02_c01.jpg scan_box=806,1918,1057,1998 size=700x223 on=G05
2026-12-02 09:03:12 UTC  READINGS  places=33 letters=64 seen_sha256=183882e689c5a925aa9d74d133d01ae5769a40945cd58fefae58359ec1b60a0f
2026-12-02 09:04:27 UTC  CROP  P36 P36_c02.jpg scan_box=1001,1438,1172,1515 size=700x315
2026-12-02 09:05:43 UTC  CROP  X03 X03_c01.jpg scan_box=164,204,345,296 size=700x356 on=G01
2026-12-02 09:08:36 UTC  APPLY-STOPPED  out/extra.tsv, row 3: the text under `before` stands 2 times in sealed/base.tex; give a stretch that stands there once, copied exactly (a word or two beside it as they stand, in both columns).
2026-12-02 09:08:57 UTC  APPLY  places=33 changed=17 page_sha256=c1a93fffefea00e612d1113ae1c36c778053519c051b3aadcadad229e4d2c839 answers_sha256=b92a8c5f698a17ea60e7e87100a04059ff02e9d665cda14f7afb2f7ec2a8f70c unknown_commands=0
2026-12-02 09:08:57 UTC  DONE  all conditions hold
2026-12-02 09:29:43 UTC  DONE  all conditions hold
```
