# How the run worked: P83_01_83_010

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P83_01_83_010

Page: cote 83, scan 10. Written by tools/done.py from out/progress.log, 2026-12-02 08:37:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 3 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 7 |
| low | 4 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:22:37 UTC  PLACES  places=18 pictures=7 his=0 placed_by_map=21
2026-12-02 08:23:44 UTC  CROP  P01 P01_c01.jpg scan_box=175,74,512,140 size=700x137
2026-12-02 08:23:45 UTC  CROP  P03 P03_c01.jpg scan_box=755,78,1099,151 size=700x149
2026-12-02 08:23:45 UTC  CROP  P04 P04_c01.jpg scan_box=396,154,683,254 size=700x244
2026-12-02 08:23:45 UTC  CROP  P05 P05_c01.jpg scan_box=600,248,791,309 size=700x224
2026-12-02 08:23:45 UTC  CROP  P06 P06_c01.jpg scan_box=978,127,1397,227 size=700x167
2026-12-02 08:23:45 UTC  CROP  P07 P07_c01.jpg scan_box=1364,130,1570,230 size=700x340
2026-12-02 08:23:45 UTC  CROP  P08 P08_c01.jpg scan_box=947,221,1104,300 size=700x352
2026-12-02 08:23:45 UTC  CROP  P09 P09_c01.jpg scan_box=1071,304,1276,369 size=700x222
2026-12-02 08:23:46 UTC  CROP  P11 P11_c01.jpg scan_box=1093,428,1573,501 size=700x106
2026-12-02 08:23:46 UTC  CROP  P13 P13_c01.jpg scan_box=733,776,1122,920 size=700x259
2026-12-02 08:23:46 UTC  CROP  P13 P13_c02.jpg scan_box=1252,836,1576,949 size=700x244 on=G03
2026-12-02 08:23:46 UTC  CROP  P14 P14_c01.jpg scan_box=194,942,836,1062 size=700x131
2026-12-02 08:23:46 UTC  CROP  P15 P15_c01.jpg scan_box=159,1066,480,1145 size=700x172
2026-12-02 08:23:46 UTC  CROP  P16 P16_c01.jpg scan_box=413,1145,1008,1322 size=700x208
2026-12-02 08:23:46 UTC  CROP  P16 P16_c02.jpg scan_box=468,1397,756,1583 size=700x452 on=G05
2026-12-02 08:23:47 UTC  CROP  P17 P17_c01.jpg scan_box=1077,1351,1489,1546 size=700x331
2026-12-02 08:23:47 UTC  CROP  P19 P19_c01.jpg scan_box=874,1672,1130,1861 size=700x517
2026-12-02 08:23:47 UTC  CROP  P19 P19_c02.jpg scan_box=1337,1738,1631,1812 size=700x176
2026-12-02 08:23:47 UTC  CROP  P20 P20_c01.jpg scan_box=244,1927,648,2062 size=700x234
2026-12-02 08:23:47 UTC  CROP  P20 P20_c02.jpg scan_box=101,2065,618,2194 size=700x175
2026-12-02 08:23:48 UTC  CROP  P20 P20_c03.jpg scan_box=102,2214,739,2343 size=700x142
2026-12-02 08:23:48 UTC  CROP  P21 P21_c01.jpg scan_box=866,1896,1360,2003 size=700x152
2026-12-02 08:23:48 UTC  CROP  P21 P21_c02.jpg scan_box=844,2232,1210,2345 size=700x216
2026-12-02 08:23:48 UTC  CROP  P21 P21_c03.jpg scan_box=1384,1951,1629,2099 size=700x423
2026-12-02 08:26:04 UTC  READINGS  places=18 letters=35 seen_sha256=2f7fa57eaea1db54f013053371b60416075d2821c3b6a914c01929cdd33b4053
2026-12-02 08:32:29 UTC  APPLY  places=18 changed=9 page_sha256=aea6805d9f31528fad547df2b0ffca631538165ecc7f568aca051c336af91914 answers_sha256=b121a5fb49914af0cbceef3a8d15e53091bd3ef1f5f917493b00ca4568119cf5 unknown_commands=0
2026-12-02 08:32:29 UTC  DONE  all conditions hold
2026-12-02 08:37:47 UTC  DONE  all conditions hold
```
