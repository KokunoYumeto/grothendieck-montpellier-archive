# How the run worked: Q161x2_04_161-2_081

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x2_04_161-2_081

Page: cote 161-2, scan 81. Written by tools/done.py from out/progress.log, 2026-12-02 08:55:06 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 35 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 35 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

35 places listed.

| by choice | places |
|---|---|
| a letter | 28 |
| mine | 6 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 4 |
| SENSE | 3 |
| SKELETON | 5 |
| STROKE | 21 |

| confidence | places |
|---|---|
| high | 24 |
| low | 1 |
| medium | 10 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 27 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:42:52 UTC  PLACES  places=35 pictures=5 his=0 placed_by_map=41
2026-12-02 08:44:45 UTC  CROP  P01 P01_c01.jpg scan_box=199,223,306,324 size=700x661
2026-12-02 08:44:45 UTC  CROP  P03 P03_c01.jpg scan_box=215,350,312,439 size=700x642
2026-12-02 08:44:45 UTC  CROP  P04 P04_c01.jpg scan_box=509,346,724,445 size=700x322
2026-12-02 08:44:45 UTC  CROP  P05 P05_c01.jpg scan_box=328,512,432,586 size=700x498
2026-12-02 08:44:45 UTC  CROP  P06 P06_c01.jpg scan_box=634,517,736,581 size=700x439
2026-12-02 08:44:46 UTC  CROP  P07 P07_c01.jpg scan_box=217,576,303,659 size=700x676
2026-12-02 08:44:46 UTC  CROP  P09 P09_c01.jpg scan_box=526,574,831,663 size=700x204
2026-12-02 08:44:46 UTC  CROP  P10 P10_c01.jpg scan_box=218,655,303,723 size=700x560
2026-12-02 08:44:46 UTC  CROP  P12 P12_c01.jpg scan_box=221,714,313,783 size=700x525
2026-12-02 08:44:46 UTC  CROP  P14 P14_c01.jpg scan_box=215,770,355,860 size=700x450
2026-12-02 08:44:46 UTC  CROP  P16 P16_c01.jpg scan_box=214,889,345,987 size=700x524
2026-12-02 08:44:47 UTC  CROP  P18 P18_c01.jpg scan_box=551,996,655,1055 size=700x397
2026-12-02 08:44:47 UTC  CROP  P20 P20_c01.jpg scan_box=1419,1091,1463,1144 size=581x700
2026-12-02 08:44:47 UTC  CROP  P21 P21_c01.jpg scan_box=239,1142,325,1221 size=700x643
2026-12-02 08:44:47 UTC  CROP  P22 P22_c01.jpg scan_box=830,1152,934,1216 size=700x431
2026-12-02 08:44:47 UTC  CROP  P23 P23_c01.jpg scan_box=1060,1160,1150,1217 size=700x443
2026-12-02 08:44:47 UTC  CROP  P24 P24_c01.jpg scan_box=1347,1120,1592,1221 size=700x289
2026-12-02 08:44:47 UTC  CROP  P25 P25_c01.jpg scan_box=947,1206,1143,1264 size=700x207
2026-12-02 08:45:37 UTC  CROP  P26 P26_c01.jpg scan_box=1255,1199,1420,1260 size=700x259
2026-12-02 08:45:37 UTC  CROP  P27 P27_c01.jpg scan_box=1315,1239,1403,1290 size=700x406
2026-12-02 08:45:37 UTC  CROP  P28 P28_c01.jpg scan_box=1533,1239,1621,1291 size=700x414
2026-12-02 08:45:37 UTC  CROP  P29 P29_c01.jpg scan_box=239,1243,336,1322 size=700x570
2026-12-02 08:45:37 UTC  CROP  P31 P31_c01.jpg scan_box=236,1392,343,1477 size=700x556
2026-12-02 08:45:38 UTC  CROP  P32 P32_c01.jpg scan_box=153,1351,369,1548 size=700x638 on=page.jpg
2026-12-02 08:45:38 UTC  CROP  P33 P33_c01.jpg scan_box=263,1478,341,1550 size=700x646
2026-12-02 08:45:38 UTC  CROP  P34 P34_c01.jpg scan_box=264,1549,346,1623 size=700x632
2026-12-02 08:45:38 UTC  CROP  P35 P35_c01.jpg scan_box=746,1538,878,1617 size=700x419
2026-12-02 08:45:38 UTC  CROP  P36 P36_c01.jpg scan_box=741,1593,969,1672 size=700x243
2026-12-02 08:45:38 UTC  CROP  P37 P37_c01.jpg scan_box=852,1774,1253,1872 size=700x171
2026-12-02 08:45:39 UTC  CROP  P38 P38_c01.jpg scan_box=937,1830,1126,1893 size=700x233
2026-12-02 08:45:39 UTC  CROP  P39 P39_c01.jpg scan_box=1156,1830,1274,1881 size=700x303
2026-12-02 08:45:39 UTC  CROP  P40 P40_c01.jpg scan_box=1304,1799,1377,1879 size=639x700
2026-12-02 08:45:39 UTC  CROP  P41 P41_c01.jpg scan_box=1372,1826,1421,1872 size=700x657
2026-12-02 08:45:39 UTC  CROP  P42 P42_c01.jpg scan_box=1419,1796,1534,1890 size=700x572
2026-12-02 08:45:39 UTC  CROP  P43 P43_c01.jpg scan_box=3,121,208,554 size=331x700
2026-12-02 08:47:06 UTC  READINGS  places=35 letters=70 seen_sha256=1b46b8a7558d72d564af777550502778ad5183ea9a8c947a66a3158f6ad4e54e
2026-12-02 08:49:04 UTC  CROP  P43 P43_c02.jpg scan_box=11,326,165,526 size=539x700 on=page.jpg
2026-12-02 08:51:15 UTC  APPLY  places=35 changed=8 page_sha256=deba7c915be04347f09b25e8eabd6d03d706362a3a9b0063cf2e0160e7a2fd04 answers_sha256=05504ed5d1f383c0a53d50d0a6ca110ff4f4bdef41509f49209eca3b8b04d872 unknown_commands=0
2026-12-02 08:51:15 UTC  DONE  all conditions hold
2026-12-02 08:55:06 UTC  DONE  all conditions hold
```
