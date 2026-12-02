# How the run worked: Q161x5_03_161-5_029

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x5_03_161-5_029

Page: cote 161-5, scan 29. Written by tools/done.py from out/progress.log, 2026-12-02 09:42:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 8 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SKELETON | 3 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 3 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:21:03 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=17
2026-12-02 09:25:01 UTC  CROP  P01 P01_c01.jpg scan_box=1240,164,1591,269 size=700x209
2026-12-02 09:25:02 UTC  CROP  P02 P02_c01.jpg scan_box=200,273,390,355 size=700x302
2026-12-02 09:25:02 UTC  CROP  P02 P02_c02.jpg scan_box=429,257,721,389 size=700x316
2026-12-02 09:25:02 UTC  CROP  P05 P05_c01.jpg scan_box=859,573,1007,660 size=700x411
2026-12-02 09:25:02 UTC  CROP  P07 P07_c01.jpg scan_box=536,720,919,824 size=700x190
2026-12-02 09:25:02 UTC  CROP  P07 P07_c02.jpg scan_box=927,711,1377,824 size=700x176
2026-12-02 09:25:02 UTC  CROP  P08 P08_c01.jpg scan_box=679,815,809,922 size=700x576
2026-12-02 09:25:02 UTC  CROP  P09 P09_c01.jpg scan_box=1425,818,1586,903 size=700x370
2026-12-02 09:25:03 UTC  CROP  P10 P10_c01.jpg scan_box=269,991,692,1081 size=700x149
2026-12-02 09:25:03 UTC  CROP  P12 P12_c01.jpg scan_box=104,1134,718,1241 size=700x122 on=G03
2026-12-02 09:25:03 UTC  CROP  P13 P13_c01.jpg scan_box=309,1311,571,1431 size=700x321
2026-12-02 09:25:03 UTC  CROP  P14 P14_c01.jpg scan_box=407,1465,559,1574 size=700x502
2026-12-02 09:25:03 UTC  CROP  P14 P14_c02.jpg scan_box=576,1460,780,1626 size=700x570
2026-12-02 09:25:03 UTC  CROP  P15 P15_c01.jpg scan_box=317,1616,801,1727 size=700x161
2026-12-02 09:25:04 UTC  CROP  P16 P16_c01.jpg scan_box=157,1760,512,1855 size=700x187
2026-12-02 09:25:04 UTC  CROP  P16 P16_c02.jpg scan_box=511,1694,990,1841 size=700x215
2026-12-02 09:25:04 UTC  CROP  P17 P17_c01.jpg scan_box=147,1846,826,1985 size=700x143
2026-12-02 09:25:04 UTC  CROP  P17 P17_c02.jpg scan_box=136,1998,836,2103 size=700x105 on=G05
2026-12-02 09:25:04 UTC  CROP  P18 P18_c01.jpg scan_box=947,1914,1186,2153 size=700x700
2026-12-02 09:25:04 UTC  CROP  P18 P18_c02.jpg scan_box=360,2095,668,2217 size=700x277
2026-12-02 09:25:04 UTC  CROP  P19 P19_c01.jpg scan_box=66,428,260,923 size=274x700 on=page.jpg
2026-12-02 09:25:04 UTC  CROP  P21 P21_c01.jpg scan_box=35,2040,130,2203 size=408x700 on=G05
2026-12-02 09:28:04 UTC  READINGS  places=17 letters=33 seen_sha256=ce5add97d0e44d0f969f98453a243fd58bdd7e312ef5af6be4c1206dff6afa64
2026-12-02 09:30:59 UTC  CROP  P17 P17_c03.jpg scan_box=1130,1244,1518,1697 size=600x700 on=G03
2026-12-02 09:30:59 UTC  CROP  P19 P19_c02.jpg scan_box=91,1552,242,1697 size=700x672 on=G04
2026-12-02 09:36:29 UTC  CROP  X01 X01_c01.jpg scan_box=1248,166,1587,268 size=700x211 on=G01
2026-12-02 09:39:44 UTC  APPLY  places=17 changed=14 page_sha256=f932fecfa44c2202db4a945da5d65d55b4209e2a6c853413357c59ecf3c6d665 answers_sha256=59142c6b9595a7bdbfe199c1ce18e678eefd14a6459e49f68b6a8c8293369aa1 unknown_commands=0
2026-12-02 09:39:44 UTC  DONE  all conditions hold
2026-12-02 09:41:46 UTC  APPLY  places=17 changed=14 page_sha256=f932fecfa44c2202db4a945da5d65d55b4209e2a6c853413357c59ecf3c6d665 answers_sha256=edadffce85e0a521b8726485e603b9d7800c712372ec9a7a20d14393eab861a5 unknown_commands=0
2026-12-02 09:41:46 UTC  DONE  all conditions hold
2026-12-02 09:42:48 UTC  DONE  all conditions hold
```
