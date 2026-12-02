# How the run worked: Q131_03_131_023

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q131_03_131_023

Page: cote 131, scan 23. Written by tools/done.py from out/progress.log, 2026-12-02 12:05:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 31 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 32 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

31 places listed.

| by choice | places |
|---|---|
| a letter | 21 |
| mine | 2 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 11 |
| PAGE | 5 |
| SKELETON | 4 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 23 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 18 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:28:04 UTC  PLACES  places=31 pictures=5 his=0 placed_by_map=34
2026-12-02 11:30:13 UTC  CROP  P01 P01_c01.jpg scan_box=290,118,604,246 size=700x285
2026-12-02 11:30:13 UTC  CROP  P03 P03_c01.jpg scan_box=1082,163,1386,267 size=700x239
2026-12-02 11:30:13 UTC  CROP  P04 P04_c01.jpg scan_box=315,280,657,388 size=700x221
2026-12-02 11:30:13 UTC  CROP  P04 P04_c02.jpg scan_box=328,224,1153,301 size=700x65
2026-12-02 11:30:13 UTC  CROP  P05 P05_c01.jpg scan_box=197,383,340,476 size=700x455
2026-12-02 11:30:13 UTC  CROP  P06 P06_c01.jpg scan_box=200,477,290,567 size=700x700
2026-12-02 11:30:14 UTC  CROP  P07 P07_c01.jpg scan_box=276,483,336,557 size=568x700
2026-12-02 11:30:14 UTC  CROP  P08 P08_c01.jpg scan_box=227,569,444,687 size=700x381
2026-12-02 11:30:14 UTC  CROP  P09 P09_c01.jpg scan_box=1198,644,1600,723 size=700x138
2026-12-02 11:30:14 UTC  CROP  P10 P10_c01.jpg scan_box=925,855,1141,922 size=700x217
2026-12-02 11:30:14 UTC  CROP  P12 P12_c01.jpg scan_box=928,999,1050,1081 size=700x470
2026-12-02 11:30:15 UTC  CROP  P14 P14_c01.jpg scan_box=600,1105,670,1163 size=700x580
2026-12-02 11:30:15 UTC  CROP  P15 P15_c01.jpg scan_box=663,1057,957,1155 size=700x233
2026-12-02 11:30:15 UTC  CROP  P17 P17_c01.jpg scan_box=506,1176,1021,1280 size=700x141
2026-12-02 11:30:15 UTC  CROP  P18 P18_c01.jpg scan_box=1394,1149,1669,1259 size=700x280
2026-12-02 11:30:15 UTC  CROP  P19 P19_c01.jpg scan_box=698,1385,764,1447 size=700x658
2026-12-02 11:30:16 UTC  CROP  P20 P20_c01.jpg scan_box=921,1378,1017,1442 size=700x467
2026-12-02 11:30:16 UTC  CROP  P21 P21_c01.jpg scan_box=1444,1368,1603,1453 size=700x374
2026-12-02 11:30:16 UTC  CROP  P22 P22_c01.jpg scan_box=1354,1491,1480,1582 size=700x506
2026-12-02 11:30:16 UTC  CROP  P24 P24_c01.jpg scan_box=628,1754,718,1818 size=700x498
2026-12-02 11:30:16 UTC  CROP  P25 P25_c01.jpg scan_box=1204,1729,1415,1808 size=700x262
2026-12-02 11:30:16 UTC  CROP  P27 P27_c01.jpg scan_box=932,1871,999,1938 size=700x700
2026-12-02 11:30:17 UTC  CROP  P28 P28_c01.jpg scan_box=1438,1864,1513,1937 size=700x681
2026-12-02 11:30:17 UTC  CROP  P29 P29_c01.jpg scan_box=1224,1798,1662,1940 size=700x227
2026-12-02 11:30:17 UTC  CROP  P31 P31_c01.jpg scan_box=1317,1945,1646,2023 size=700x166 on=G05
2026-12-02 11:30:17 UTC  CROP  P32 P32_c01.jpg scan_box=628,2022,924,2100 size=700x184
2026-12-02 11:30:17 UTC  CROP  P33 P33_c01.jpg scan_box=988,2014,1367,2112 size=700x181
2026-12-02 11:30:18 UTC  CROP  P34 P34_c01.jpg scan_box=1407,2025,1664,2105 size=700x218
2026-12-02 11:30:18 UTC  CROP  P35 P35_c01.jpg scan_box=0,22,355,382 size=690x700 on=page.jpg
2026-12-02 11:30:18 UTC  CROP  P36 P36_c01.jpg scan_box=7,324,263,633 size=580x700 on=page.jpg
2026-12-02 11:32:29 UTC  CROP  P35 P35_c02.jpg scan_box=0,11,355,626 size=404x700 on=page.jpg
2026-12-02 11:32:29 UTC  CROP  P04 P04_c03.jpg scan_box=538,225,690,287 size=700x286
2026-12-02 11:34:57 UTC  READINGS  places=31 letters=60 seen_sha256=03fcaa6c9df6546e88088d36d050a03fb2065d9a452ba2f647d85ba9ef3f43ac
2026-12-02 11:37:46 UTC  CROP  P17 P17_c02.jpg scan_box=856,1171,1097,1262 size=700x264
2026-12-02 11:37:46 UTC  CROP  P24 P24_c02.jpg scan_box=430,1736,1001,1828 size=700x113
2026-12-02 11:37:46 UTC  CROP  P11 P11_c01.jpg scan_box=475,919,1003,985 size=700x88
2026-12-02 11:41:52 UTC  APPLY  places=31 changed=11 page_sha256=e6d9b954b1d6616f0dae7ffdb8a08387b8a8d319666dc684741dde2beb8a1f5e answers_sha256=5d129e4ee8a49bbd0a273b5750320935ee9bcec4d76ee59d4fae49ad0efef340 unknown_commands=0
2026-12-02 11:41:52 UTC  DONE  all conditions hold
2026-12-02 12:05:10 UTC  DONE  all conditions hold
```
