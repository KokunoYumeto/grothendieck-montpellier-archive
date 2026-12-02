# How the run worked: Q161x6_03_161-6_015

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x6_03_161-6_015

Page: cote 161-6, scan 15. Written by tools/done.py from out/progress.log, 2026-12-02 09:48:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 34 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 4 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 4 |
| SENSE | 2 |
| STROKE | 14 |

| confidence | places |
|---|---|
| high | 17 |
| low | 4 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 20 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:16:20 UTC  PLACES  places=27 pictures=6 his=0 placed_by_map=28
2026-12-02 09:18:33 UTC  CROP  P01 P01_c01.jpg scan_box=38,110,207,277 size=700x692
2026-12-02 09:18:33 UTC  CROP  P02 P02_c01.jpg scan_box=214,118,455,323 size=700x595
2026-12-02 09:18:34 UTC  CROP  P03 P03_c01.jpg scan_box=604,133,719,187 size=700x329
2026-12-02 09:18:34 UTC  CROP  P04 P04_c01.jpg scan_box=1049,133,1151,188 size=700x377
2026-12-02 09:18:34 UTC  CROP  P05 P05_c01.jpg scan_box=458,197,668,276 size=700x263
2026-12-02 09:18:34 UTC  CROP  P05 P05_c02.jpg scan_box=863,197,1298,275 size=700x126
2026-12-02 09:18:34 UTC  CROP  P06 P06_c01.jpg scan_box=872,237,1154,326 size=700x221
2026-12-02 09:18:34 UTC  CROP  P08 P08_c01.jpg scan_box=780,343,914,419 size=700x397
2026-12-02 09:18:34 UTC  CROP  P09 P09_c01.jpg scan_box=1004,336,1234,417 size=700x247
2026-12-02 09:18:35 UTC  CROP  P10 P10_c01.jpg scan_box=775,425,1025,524 size=700x277
2026-12-02 09:18:35 UTC  CROP  P11 P11_c01.jpg scan_box=1127,566,1283,726 size=682x700 on=G03
2026-12-02 09:18:35 UTC  CROP  P12 P12_c01.jpg scan_box=1327,570,1609,649 size=700x196 on=G03
2026-12-02 09:18:35 UTC  CROP  P12 P12_c02.jpg scan_box=1373,650,1703,718 size=700x144 on=G03
2026-12-02 09:18:35 UTC  CROP  P13 P13_c01.jpg scan_box=1359,739,1553,809 size=700x253 on=G03
2026-12-02 09:18:35 UTC  CROP  P14 P14_c01.jpg scan_box=550,800,627,891 size=592x700 on=G03
2026-12-02 09:18:36 UTC  CROP  P15 P15_c01.jpg scan_box=564,895,640,968 size=700x672
2026-12-02 09:18:36 UTC  CROP  P16 P16_c01.jpg scan_box=645,902,726,980 size=700x674
2026-12-02 09:18:36 UTC  CROP  P17 P17_c01.jpg scan_box=489,987,959,1205 size=700x325 on=G04
2026-12-02 09:18:36 UTC  CROP  P18 P18_c01.jpg scan_box=1009,975,1222,1066 size=700x299
2026-12-02 09:18:36 UTC  CROP  P19 P19_c01.jpg scan_box=1271,800,1709,879 size=700x126
2026-12-02 09:18:36 UTC  CROP  P19 P19_c02.jpg scan_box=1275,870,1559,1062 size=700x473
2026-12-02 09:18:36 UTC  CROP  P20 P20_c01.jpg scan_box=1137,1090,1466,1167 size=700x164
2026-12-02 09:19:04 UTC  CROP  P21 P21_c01.jpg scan_box=390,1203,854,1538 size=700x505
2026-12-02 09:19:05 UTC  CROP  P22 P22_c01.jpg scan_box=8,1340,279,1501 size=700x416
2026-12-02 09:19:05 UTC  CROP  P22 P22_c02.jpg scan_box=971,1200,1433,1400 size=700x303
2026-12-02 09:19:05 UTC  CROP  P22 P22_c03.jpg scan_box=962,1414,1703,1598 size=700x174
2026-12-02 09:19:05 UTC  CROP  P23 P23_c01.jpg scan_box=67,1550,343,1643 size=700x236
2026-12-02 09:19:05 UTC  CROP  P24 P24_c01.jpg scan_box=116,1678,373,1772 size=700x256
2026-12-02 09:19:05 UTC  CROP  P25 P25_c01.jpg scan_box=470,1634,679,1834 size=700x670
2026-12-02 09:19:05 UTC  CROP  P26 P26_c01.jpg scan_box=727,1644,983,1729 size=700x232
2026-12-02 09:19:06 UTC  CROP  P27 P27_c01.jpg scan_box=571,1891,751,1969 size=700x303 on=G06
2026-12-02 09:19:06 UTC  CROP  P27 P27_c02.jpg scan_box=771,1809,934,1973 size=696x700
2026-12-02 09:19:06 UTC  CROP  P28 P28_c01.jpg scan_box=955,1943,1531,2021 size=700x95 on=G06
2026-12-02 09:19:06 UTC  CROP  P28 P28_c02.jpg scan_box=955,2106,1517,2196 size=700x112 on=G06
2026-12-02 09:20:16 UTC  READINGS  places=27 letters=54 seen_sha256=14105dc21e4763734384223683dd6d0e3a026289c1c9e858933cb681f97ada62
2026-12-02 09:20:57 UTC  CROP  P02 P02_c02.jpg scan_box=214,274,451,361 size=700x257
2026-12-02 09:20:57 UTC  CROP  X01 X01_c01.jpg scan_box=29,315,336,497 size=700x415 on=G01
2026-12-02 09:20:58 UTC  CROP  P28 P28_c03.jpg scan_box=485,2125,751,2202 size=700x203 on=G06
2026-12-02 09:20:58 UTC  CROP  P21 P21_c02.jpg scan_box=671,1294,855,1389 size=700x361 on=G04
2026-12-02 09:23:09 UTC  APPLY  places=27 changed=7 page_sha256=f460c19c78cd60db216fcbb2c35f979a75a2d6724e4f061bedb0ac2bfcfa25cc answers_sha256=4a40ddfc28bb3311890b7242c220a3bfe1c905ac1aaaca82d85852468498d97b unknown_commands=0
2026-12-02 09:23:09 UTC  DONE  all conditions hold
2026-12-02 09:47:26 UTC  APPLY  places=27 changed=8 page_sha256=b14b570fbc6f7d9cca3029b93c75654f032c75f5b20c872abfc9daf3ff43373a answers_sha256=f60a3f9f6e93f67caf28857f34c53c1a2d922d5a3ae4a80e786ee36bfaeac637 unknown_commands=0
2026-12-02 09:47:26 UTC  DONE  all conditions hold
2026-12-02 09:48:36 UTC  DONE  all conditions hold
```
