# How the run worked: Q11_32_11_036

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q11_32_11_036

Page: cote 11, scan 36. Written by tools/done.py from out/progress.log, 2026-12-02 09:03:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 8 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 8 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 17 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 8 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:35:02 UTC  PLACES  places=23 pictures=5 his=0 placed_by_map=35
2026-12-02 08:35:55 UTC  CROP  P02 P02_c01.jpg scan_box=548,129,639,185 size=700x431
2026-12-02 08:35:55 UTC  CROP  P03 P03_c01.jpg scan_box=1227,133,1305,201 size=700x610
2026-12-02 08:35:56 UTC  CROP  P04 P04_c01.jpg scan_box=256,183,601,271 size=700x179
2026-12-02 08:35:56 UTC  CROP  P08 P08_c01.jpg scan_box=439,365,717,453 size=700x222
2026-12-02 08:35:57 UTC  CROP  P08 P08_c02.jpg scan_box=782,363,989,447 size=700x284
2026-12-02 08:35:57 UTC  CROP  P09 P09_c01.jpg scan_box=1127,360,1340,417 size=700x187
2026-12-02 08:35:58 UTC  CROP  P10 P10_c01.jpg scan_box=1492,339,1648,402 size=700x283
2026-12-02 08:35:58 UTC  CROP  P11 P11_c01.jpg scan_box=266,463,576,541 size=700x176
2026-12-02 08:35:58 UTC  CROP  P12 P12_c01.jpg scan_box=788,419,1404,476 size=700x65
2026-12-02 08:35:59 UTC  CROP  P15 P15_c01.jpg scan_box=1275,504,1458,568 size=700x245
2026-12-02 08:35:59 UTC  CROP  P19 P19_c01.jpg scan_box=591,799,745,891 size=700x418
2026-12-02 08:35:59 UTC  CROP  P22 P22_c01.jpg scan_box=537,861,739,955 size=700x326
2026-12-02 08:35:59 UTC  CROP  P25 P25_c01.jpg scan_box=1019,932,1143,1009 size=700x435
2026-12-02 08:36:00 UTC  CROP  P26 P26_c01.jpg scan_box=1097,1082,1328,1169 size=700x264
2026-12-02 08:36:00 UTC  CROP  P28 P28_c01.jpg scan_box=581,1312,1244,1418 size=700x112
2026-12-02 08:36:00 UTC  CROP  P31 P31_c01.jpg scan_box=1026,1443,1440,1537 size=700x159
2026-12-02 08:36:00 UTC  CROP  P33 P33_c01.jpg scan_box=815,1672,979,1739 size=700x286
2026-12-02 08:36:01 UTC  CROP  P34 P34_c01.jpg scan_box=310,1766,561,1855 size=700x248
2026-12-02 08:36:01 UTC  CROP  P35 P35_c01.jpg scan_box=301,1906,476,1962 size=700x224
2026-12-02 08:36:54 UTC  READINGS  places=23 letters=45 seen_sha256=7200b38d01615d5389779753a5a3481eb35746e6b605b4819e01fadb34894fca
2026-12-02 08:37:53 UTC  CROP  P07 P07_c01.jpg scan_box=850,276,915,352 size=599x700 on=G01
2026-12-02 08:37:53 UTC  CROP  P21 P21_c01.jpg scan_box=1392,775,1467,829 size=700x504 on=G02
2026-12-02 08:37:53 UTC  CROP  P11 P11_c02.jpg scan_box=607,469,773,531 size=700x261
2026-12-02 08:37:53 UTC  CROP  P05 P05_c01.jpg scan_box=844,198,1028,257 size=700x224
2026-12-02 08:37:54 UTC  CROP  X01 X01_c01.jpg scan_box=1080,1854,1458,1945 size=700x169 on=G05
2026-12-02 08:37:54 UTC  CROP  P35 P35_c02.jpg scan_box=779,2004,1638,2182 size=700x145 on=page.jpg
2026-12-02 08:38:42 UTC  CROP  X02 X02_c01.jpg scan_box=781,201,937,257 size=700x251 on=G01
2026-12-02 08:38:42 UTC  CROP  X03 X03_c01.jpg scan_box=1538,1117,1709,1189 size=700x295 on=G03
2026-12-02 08:39:59 UTC  APPLY  places=23 changed=14 page_sha256=d485ed93b4960c47d0eca73bc5949252847330394124b51bf5d5ea2e4af75df7 answers_sha256=26133b4330a46baba51c709ffc279552b7f08bbf2163b3ec0301348fdf6a32d4 unknown_commands=0
2026-12-02 08:39:59 UTC  DONE  all conditions hold
2026-12-02 09:03:30 UTC  DONE  all conditions hold
```
