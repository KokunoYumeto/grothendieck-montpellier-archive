# How the run worked: Q27_01_27_007

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q27_01_27_007

Page: cote 27, scan 7. Written by tools/done.py from out/progress.log, 2026-12-02 09:04:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 5 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 17 |
| SENSE | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 16 |
| low | 3 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 17 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:43:06 UTC  PLACES  places=26 pictures=6 his=0 placed_by_map=36
2026-12-02 08:44:00 UTC  CROP  P01 P01_c01.jpg scan_box=415,149,650,195 size=700x137
2026-12-02 08:44:00 UTC  CROP  P02 P02_c01.jpg scan_box=791,107,948,191 size=700x375
2026-12-02 08:44:00 UTC  CROP  P03 P03_c01.jpg scan_box=921,154,968,196 size=700x626
2026-12-02 08:44:00 UTC  CROP  P04 P04_c01.jpg scan_box=639,206,704,279 size=623x700
2026-12-02 08:44:00 UTC  CROP  P05 P05_c01.jpg scan_box=1187,193,1318,281 size=700x470
2026-12-02 08:44:01 UTC  CROP  P08 P08_c01.jpg scan_box=786,517,925,572 size=700x277
2026-12-02 08:44:01 UTC  CROP  P09 P09_c01.jpg scan_box=999,520,1064,574 size=700x582
2026-12-02 08:44:01 UTC  CROP  P11 P11_c01.jpg scan_box=586,582,1045,646 size=700x98
2026-12-02 08:44:01 UTC  CROP  P13 P13_c01.jpg scan_box=1241,725,1354,785 size=700x372
2026-12-02 08:44:01 UTC  CROP  P14 P14_c01.jpg scan_box=451,793,726,861 size=700x173
2026-12-02 08:44:01 UTC  CROP  P15 P15_c01.jpg scan_box=1174,797,1427,868 size=700x196
2026-12-02 08:44:02 UTC  CROP  P16 P16_c01.jpg scan_box=1622,808,1668,868 size=537x700
2026-12-02 08:44:02 UTC  CROP  P18 P18_c01.jpg scan_box=659,936,745,991 size=700x448
2026-12-02 08:44:02 UTC  CROP  P19 P19_c01.jpg scan_box=966,1009,1114,1064 size=700x260
2026-12-02 08:44:02 UTC  CROP  P21 P21_c01.jpg scan_box=637,1076,691,1149 size=518x700
2026-12-02 08:44:02 UTC  CROP  P22 P22_c01.jpg scan_box=371,1307,506,1378 size=700x368
2026-12-02 08:44:02 UTC  CROP  P23 P23_c01.jpg scan_box=228,1450,939,1515 size=700x64
2026-12-02 08:44:03 UTC  CROP  P24 P24_c01.jpg scan_box=770,1533,855,1583 size=700x412
2026-12-02 08:44:03 UTC  CROP  P25 P25_c01.jpg scan_box=1220,1513,1333,1581 size=700x421
2026-12-02 08:44:03 UTC  CROP  P27 P27_c01.jpg scan_box=404,1567,669,1644 size=700x203
2026-12-02 08:44:03 UTC  CROP  P28 P28_c01.jpg scan_box=747,1565,1035,1619 size=700x131
2026-12-02 08:44:03 UTC  CROP  P30 P30_c01.jpg scan_box=600,1730,666,1792 size=700x658
2026-12-02 08:44:03 UTC  CROP  P32 P32_c01.jpg scan_box=1142,1803,1199,1867 size=623x700
2026-12-02 08:44:04 UTC  CROP  P33 P33_c01.jpg scan_box=221,1863,362,1939 size=700x377
2026-12-02 08:44:04 UTC  CROP  P34 P34_c01.jpg scan_box=1037,1846,1650,1928 size=700x94
2026-12-02 08:44:04 UTC  CROP  P36 P36_c01.jpg scan_box=827,1933,972,2006 size=700x352
2026-12-02 08:46:21 UTC  READINGS  places=26 letters=51 seen_sha256=b781d3ba167bb05e8c32c96ea5abbad28e7c5fe9a4cf09912c3ca1ff192209a6
2026-12-02 08:53:03 UTC  CROP  P26 P26_c01.jpg scan_box=233,1583,361,1651 size=700x372
2026-12-02 08:53:03 UTC  CROP  X01 X01_c01.jpg scan_box=957,871,1091,929 size=700x303 on=G03
2026-12-02 08:53:03 UTC  CROP  P10 P10_c01.jpg scan_box=1360,512,1422,590 size=556x700
2026-12-02 08:55:49 UTC  APPLY  places=26 changed=10 page_sha256=605a43aad2e7dd6c990c0c0a4ebbfae1500eb2bdffdfe17690984158890ac8d3 answers_sha256=00964216432207f391534e13f3c9d6c46a5f16cb1696602e42726fe7155a183f unknown_commands=0
2026-12-02 08:55:49 UTC  DONE  all conditions hold
2026-12-02 08:57:40 UTC  APPLY  places=26 changed=10 page_sha256=605a43aad2e7dd6c990c0c0a4ebbfae1500eb2bdffdfe17690984158890ac8d3 answers_sha256=cf07920e27a7662802f3ce37b6c5af91a2f05fa2ea1e4069387b6ddc7f815fbd unknown_commands=0
2026-12-02 08:57:40 UTC  DONE  all conditions hold
2026-12-02 09:04:36 UTC  DONE  all conditions hold
```
