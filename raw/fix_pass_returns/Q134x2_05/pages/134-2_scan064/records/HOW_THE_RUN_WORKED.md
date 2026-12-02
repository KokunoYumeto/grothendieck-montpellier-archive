# How the run worked: Q134x2_05_134-2_064

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_05_134-2_064

Page: cote 134-2, scan 64. Written by tools/done.py from out/progress.log, 2026-12-02 12:54:06 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 6 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 9 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:35:24 UTC  PLACES  places=13 pictures=9 his=0 placed_by_map=28
2026-12-02 12:36:41 UTC  CROP  P01 P01_c01.jpg scan_box=625,225,699,297 size=700x681
2026-12-02 12:36:41 UTC  CROP  P01 P01_c02.jpg scan_box=705,240,921,299 size=700x191
2026-12-02 12:36:41 UTC  CROP  P04 P04_c01.jpg scan_box=748,498,812,566 size=659x700
2026-12-02 12:36:42 UTC  CROP  P04 P04_c02.jpg scan_box=838,508,1056,567 size=700x189
2026-12-02 12:36:42 UTC  CROP  P10 P10_c01.jpg scan_box=562,1158,819,1238 size=700x218
2026-12-02 12:36:42 UTC  CROP  P11 P11_c01.jpg scan_box=1009,1177,1076,1250 size=642x700
2026-12-02 12:36:42 UTC  CROP  P12 P12_c01.jpg scan_box=1016,1177,1075,1251 size=558x700
2026-12-02 12:36:42 UTC  CROP  P15 P15_c01.jpg scan_box=1109,1234,1283,1308 size=700x298
2026-12-02 12:36:43 UTC  CROP  P18 P18_c01.jpg scan_box=1230,1372,1392,1445 size=700x315
2026-12-02 12:36:43 UTC  CROP  P18 P18_c02.jpg scan_box=1434,1386,1553,1450 size=700x376
2026-12-02 12:36:43 UTC  CROP  P19 P19_c01.jpg scan_box=632,1514,825,1580 size=700x239
2026-12-02 12:36:43 UTC  CROP  P19 P19_c02.jpg scan_box=830,1493,1117,1582 size=700x217
2026-12-02 12:36:43 UTC  CROP  P20 P20_c01.jpg scan_box=871,1582,1090,1649 size=700x214
2026-12-02 12:36:44 UTC  CROP  P22 P22_c01.jpg scan_box=1555,1645,1640,1710 size=700x535
2026-12-02 12:36:44 UTC  CROP  P23 P23_c01.jpg scan_box=1477,1913,1570,1981 size=700x512
2026-12-02 12:36:44 UTC  CROP  P25 P25_c01.jpg scan_box=567,1980,644,2044 size=700x582
2026-12-02 12:36:44 UTC  CROP  P26 P26_c01.jpg scan_box=589,1977,654,2047 size=650x700
2026-12-02 12:38:33 UTC  READINGS  places=13 letters=22 seen_sha256=57f1165f10dc92d06a877c64c6056f3657969ae8a41d0379dbe601ce25f8ac60
2026-12-02 12:40:48 UTC  CROP  X01 X01_c01.jpg scan_box=788,182,887,234 size=700x368 on=G01
2026-12-02 12:40:48 UTC  CROP  X02 X02_c01.jpg scan_box=1342,706,1441,767 size=700x431 on=G03
2026-12-02 12:40:48 UTC  CROP  X03 X03_c01.jpg scan_box=598,919,697,972 size=700x375 on=G03
2026-12-02 12:40:49 UTC  CROP  X04 X04_c01.jpg scan_box=1178,1588,1370,1652 size=700x233 on=G06
2026-12-02 12:44:47 UTC  APPLY  places=13 changed=11 page_sha256=aedc1e169cd8835d3d1d703c19d60a118e173e6b73fcd15307939ec3bdd60c92 answers_sha256=f3890db035ca8b8650247b1feac6c759ff7d93b6e450c73d1cff7eeadb597d1f unknown_commands=1
2026-12-02 12:44:47 UTC  DONE  all conditions hold
2026-12-02 12:45:51 UTC  APPLY  places=13 changed=11 page_sha256=aedc1e169cd8835d3d1d703c19d60a118e173e6b73fcd15307939ec3bdd60c92 answers_sha256=f3890db035ca8b8650247b1feac6c759ff7d93b6e450c73d1cff7eeadb597d1f unknown_commands=1
2026-12-02 12:45:51 UTC  DONE  all conditions hold
2026-12-02 12:54:06 UTC  DONE  all conditions hold
```
