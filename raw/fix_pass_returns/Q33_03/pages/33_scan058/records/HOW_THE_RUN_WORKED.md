# How the run worked: Q33_03_33_058

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q33_03_33_058

Page: cote 33, scan 58. Written by tools/done.py from out/progress.log, 2026-12-02 12:09:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 10 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 9 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 21 |
| low | 4 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 13 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:38:40 UTC  PLACES  places=26 pictures=5 his=0 placed_by_map=29
2026-12-02 11:39:59 UTC  CROP  P02 P02_c01.jpg scan_box=987,17,1274,94 size=700x188
2026-12-02 11:39:59 UTC  CROP  P03 P03_c01.jpg scan_box=821,91,1250,155 size=700x104
2026-12-02 11:39:59 UTC  CROP  P04 P04_c01.jpg scan_box=906,327,1279,427 size=700x188
2026-12-02 11:39:59 UTC  CROP  P05 P05_c01.jpg scan_box=1011,369,1134,439 size=700x398
2026-12-02 11:39:59 UTC  CROP  P06 P06_c01.jpg scan_box=1280,357,1500,435 size=700x248
2026-12-02 11:40:00 UTC  CROP  P07 P07_c01.jpg scan_box=559,439,744,503 size=700x242
2026-12-02 11:40:00 UTC  CROP  P08 P08_c01.jpg scan_box=558,479,714,598 size=700x534
2026-12-02 11:40:00 UTC  CROP  P09 P09_c01.jpg scan_box=898,515,1015,589 size=700x443
2026-12-02 11:40:00 UTC  CROP  P10 P10_c01.jpg scan_box=1465,450,1562,538 size=700x635
2026-12-02 11:40:00 UTC  CROP  P11 P11_c01.jpg scan_box=1537,492,1693,568 size=700x341
2026-12-02 11:40:00 UTC  CROP  P12 P12_c01.jpg scan_box=243,689,748,790 size=700x140
2026-12-02 11:40:01 UTC  CROP  P13 P13_c01.jpg scan_box=168,849,440,1024 size=700x450
2026-12-02 11:40:01 UTC  CROP  P13 P13_c02.jpg scan_box=159,973,442,1084 size=700x275
2026-12-02 11:40:01 UTC  CROP  P16 P16_c01.jpg scan_box=909,1005,1128,1083 size=700x249
2026-12-02 11:40:01 UTC  CROP  P17 P17_c01.jpg scan_box=439,1252,693,1360 size=700x298
2026-12-02 11:40:01 UTC  CROP  P17 P17_c02.jpg scan_box=784,1234,1131,1340 size=700x214
2026-12-02 11:40:01 UTC  CROP  P18 P18_c01.jpg scan_box=865,1367,942,1445 size=691x700
2026-12-02 11:40:02 UTC  CROP  P19 P19_c01.jpg scan_box=409,1460,779,1566 size=700x201
2026-12-02 11:40:02 UTC  CROP  P20 P20_c01.jpg scan_box=226,1657,497,1759 size=700x263
2026-12-02 11:40:02 UTC  CROP  P22 P22_c01.jpg scan_box=410,1754,646,1859 size=700x311
2026-12-02 11:40:02 UTC  CROP  P23 P23_c01.jpg scan_box=708,1828,857,1901 size=700x343
2026-12-02 11:40:02 UTC  CROP  P24 P24_c01.jpg scan_box=1043,1807,1190,1880 size=700x348
2026-12-02 11:40:02 UTC  CROP  P25 P25_c01.jpg scan_box=230,1959,447,2040 size=700x261
2026-12-02 11:40:03 UTC  CROP  P26 P26_c01.jpg scan_box=663,1934,803,2004 size=700x350
2026-12-02 11:40:03 UTC  CROP  P27 P27_c01.jpg scan_box=1347,1881,1528,1975 size=700x364
2026-12-02 11:40:03 UTC  CROP  P28 P28_c01.jpg scan_box=654,2031,822,2095 size=700x267
2026-12-02 11:40:03 UTC  CROP  P29 P29_c01.jpg scan_box=1011,2015,1181,2088 size=700x301
2026-12-02 11:40:03 UTC  CROP  P30 P30_c01.jpg scan_box=1094,2088,1320,2162 size=700x229
2026-12-02 11:40:04 UTC  CROP  X01 X01_c01.jpg scan_box=137,530,216,751 size=250x700 on=page.jpg
2026-12-02 11:42:13 UTC  READINGS  places=26 letters=50 seen_sha256=45de08a3305468de2333495a52e008a3e956f229a633875f52ba396eaffb5877
2026-12-02 11:44:45 UTC  APPLY  places=26 changed=13 page_sha256=178899cbacea2c104b48742edeb41910afa40c55964c3916d8ba6c1cfda652b7 answers_sha256=dad620cb0943f93408109956d10e24b33a964e9c84cafdca82ff79a9c3105e27 unknown_commands=0
2026-12-02 11:44:45 UTC  DONE  all conditions hold
2026-12-02 12:04:03 UTC  APPLY  places=26 changed=13 page_sha256=178899cbacea2c104b48742edeb41910afa40c55964c3916d8ba6c1cfda652b7 answers_sha256=a41a450b6fec5220ab2c9586e21736848453d5d9bae272cba394bf2cce831233 unknown_commands=0
2026-12-02 12:04:04 UTC  DONE  all conditions hold
2026-12-02 12:09:02 UTC  DONE  all conditions hold
```
