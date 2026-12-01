# How the run worked: FIXA72_83_160

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA72_83_160

Page: cote 83, scan 160. Written by tools/done.py from out/progress.log, 2026-12-01 15:26:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 37 |
| steps 3 and 4, cut with crop.py | 11 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 11 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 15:21:22 UTC  PLACES  places=16 pictures=6 his=0 placed_by_map=12
2026-12-01 15:22:01 UTC  CROP  P01 P01_c01.jpg scan_box=781,0,1054,168 size=700x431
2026-12-01 15:22:01 UTC  CROP  P02 P02_c01.jpg scan_box=1002,173,1412,266 size=700x159
2026-12-01 15:22:01 UTC  CROP  P03 P03_c01.jpg scan_box=1089,265,1370,347 size=700x204
2026-12-01 15:22:01 UTC  CROP  P04 P04_c01.jpg scan_box=1452,284,1605,354 size=700x320
2026-12-01 15:22:01 UTC  CROP  P05 P05_c01.jpg scan_box=212,352,526,470 size=700x263
2026-12-01 15:22:01 UTC  CROP  P05 P05_c02.jpg scan_box=531,354,978,494 size=700x219
2026-12-01 15:22:01 UTC  CROP  P05 P05_c03.jpg scan_box=1002,379,1415,477 size=700x166
2026-12-01 15:22:01 UTC  CROP  P06 P06_c01.jpg scan_box=1095,477,1444,582 size=700x211
2026-12-01 15:22:01 UTC  CROP  P08 P08_c01.jpg scan_box=604,595,893,696 size=700x245
2026-12-01 15:22:01 UTC  CROP  P10 P10_c01.jpg scan_box=733,667,838,761 size=700x627
2026-12-01 15:22:01 UTC  CROP  P11 P11_c01.jpg scan_box=998,680,1169,777 size=700x397
2026-12-01 15:22:01 UTC  CROP  P12 P12_c01.jpg scan_box=524,1030,1142,1165 size=700x153
2026-12-01 15:22:01 UTC  CROP  P14 P14_c01.jpg scan_box=666,1360,1441,1443 size=700x75
2026-12-01 15:22:01 UTC  CROP  P15 P15_c01.jpg scan_box=654,1536,858,1717 size=700x621
2026-12-01 15:22:01 UTC  CROP  P15 P15_c02.jpg scan_box=858,1521,1168,1661 size=700x316
2026-12-01 15:22:02 UTC  CROP  P15 P15_c03.jpg scan_box=805,1746,1153,1945 size=700x400
2026-12-01 15:22:02 UTC  CROP  P15 P15_c04.jpg scan_box=1177,1624,1458,1936 size=630x700
2026-12-01 15:22:40 UTC  CROP  P18 P18_c01.jpg scan_box=19,123,798,510 size=700x348 on=page.jpg
2026-12-01 15:22:40 UTC  CROP  P18 P18_c02.jpg scan_box=335,127,798,339 size=700x321 on=page.jpg
2026-12-01 15:22:40 UTC  CROP  P18 P18_c03.jpg scan_box=0,354,347,662 size=700x621 on=page.jpg
2026-12-01 15:22:40 UTC  CROP  P19 P19_c01.jpg scan_box=0,574,710,1005 size=700x425 on=page.jpg
2026-12-01 15:22:40 UTC  CROP  P19 P19_c02.jpg scan_box=295,474,826,857 size=700x505 on=page.jpg
2026-12-01 15:22:40 UTC  CROP  P19 P19_c03.jpg scan_box=462,462,857,694 size=700x411 on=page.jpg
2026-12-01 15:22:40 UTC  CROP  P20 P20_c01.jpg scan_box=1411,350,1671,646 size=615x700 on=page.jpg
2026-12-01 15:22:40 UTC  CROP  P21 P21_c01.jpg scan_box=75,1562,618,2081 size=700x669 on=page.jpg
2026-12-01 15:22:41 UTC  CROP  P05 P05_c04.jpg scan_box=802,361,879,440 size=682x700
2026-12-01 15:22:41 UTC  CROP  P10 P10_c02.jpg scan_box=743,693,816,758 size=700x623
2026-12-01 15:22:41 UTC  CROP  P14 P14_c02.jpg scan_box=666,1379,832,1442 size=700x266
2026-12-01 15:22:41 UTC  CROP  P14 P14_c03.jpg scan_box=901,1372,1430,1432 size=700x79
2026-12-01 15:22:41 UTC  CROP  P15 P15_c05.jpg scan_box=626,1634,898,1730 size=700x247
2026-12-01 15:22:41 UTC  CROP  P15 P15_c06.jpg scan_box=974,1624,1081,1704 size=700x523
2026-12-01 15:23:13 UTC  CROP  P18 P18_c04.jpg scan_box=0,207,917,538 size=700x253 on=page.jpg
2026-12-01 15:23:13 UTC  CROP  P18 P18_c05.jpg scan_box=0,466,355,674 size=700x410 on=page.jpg
2026-12-01 15:23:13 UTC  CROP  P19 P19_c04.jpg scan_box=15,697,698,1084 size=700x397 on=page.jpg
2026-12-01 15:23:13 UTC  CROP  P19 P19_c05.jpg scan_box=630,442,889,638 size=700x530 on=page.jpg
2026-12-01 15:23:13 UTC  CROP  P21 P21_c02.jpg scan_box=470,1662,654,1850 size=685x700 on=page.jpg
2026-12-01 15:23:13 UTC  CROP  P14 P14_c04.jpg scan_box=1017,1375,1155,1424 size=700x249 on=G03
2026-12-01 15:23:56 UTC  READINGS  places=16 letters=25 seen_sha256=9aba34b9b0e76fd7f10d3988cbcf28de4a09571795c4658bca0bf672e4ceda51
2026-12-01 15:24:24 UTC  CROP  P14 P14_c05.jpg scan_box=1383,1343,1659,1483 size=700x355 on=page.jpg
2026-12-01 15:24:24 UTC  CROP  P19 P19_c06.jpg scan_box=1391,330,1663,630 size=635x700 on=page.jpg
2026-12-01 15:24:24 UTC  CROP  P20 P20_c02.jpg scan_box=0,693,475,1156 size=700x682 on=page.jpg
2026-12-01 15:24:24 UTC  CROP  P18 P18_c06.jpg scan_box=0,287,467,626 size=700x508 on=page.jpg
2026-12-01 15:24:24 UTC  CROP  P21 P21_c03.jpg scan_box=0,1789,558,2145 size=700x447 on=page.jpg
2026-12-01 15:24:24 UTC  CROP  P15 P15_c07.jpg scan_box=652,1572,725,1651 size=647x700
2026-12-01 15:24:24 UTC  CROP  P05 P05_c05.jpg scan_box=865,367,967,455 size=700x604
2026-12-01 15:24:24 UTC  CROP  P01 P01_c02.jpg scan_box=606,0,1089,163 size=700x236 on=page.jpg
2026-12-01 15:25:23 UTC  CROP  P20 P20_c03.jpg scan_box=303,482,849,753 size=700x347 on=page.jpg
2026-12-01 15:25:23 UTC  CROP  P18 P18_c07.jpg scan_box=135,123,726,427 size=700x360 on=page.jpg
2026-12-01 15:25:23 UTC  CROP  P15 P15_c08.jpg scan_box=946,1751,1088,1845 size=700x463 on=G03
2026-12-01 15:26:21 UTC  APPLY  places=16 changed=7 page_sha256=2abb0849633bb95c535a62be9c63ac1dacfc08dfe301b7ecc6492659ced652e4 answers_sha256=f353803ea0586acec24b71f4bc704e1239e8ab81a19c974908446a85ab88abb8 unknown_commands=0
2026-12-01 15:26:55 UTC  DONE  all conditions hold
```
