# How the run worked: Q135_01_135_009

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q135_01_135_009

Page: cote 135, scan 9. Written by tools/done.py from out/progress.log, 2026-12-03 08:45:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 6 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 12 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 10 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:31:28 UTC  PLACES  places=19 pictures=6 his=0 placed_by_map=24
2026-12-03 08:32:42 UTC  CROP  P01 P01_c01.jpg scan_box=1005,54,1224,132 size=700x249
2026-12-03 08:32:42 UTC  CROP  P02 P02_c01.jpg scan_box=1438,64,1651,155 size=700x299
2026-12-03 08:32:42 UTC  CROP  P03 P03_c01.jpg scan_box=870,143,1005,222 size=700x410
2026-12-03 08:32:43 UTC  CROP  P04 P04_c01.jpg scan_box=539,307,693,409 size=700x464
2026-12-03 08:32:43 UTC  CROP  P04 P04_c02.jpg scan_box=1016,342,1143,418 size=700x419
2026-12-03 08:32:43 UTC  CROP  P04 P04_c03.jpg scan_box=1414,359,1541,424 size=700x358
2026-12-03 08:32:43 UTC  CROP  P05 P05_c01.jpg scan_box=1177,442,1407,531 size=700x271
2026-12-03 08:32:43 UTC  CROP  P07 P07_c01.jpg scan_box=1241,627,1460,689 size=700x198
2026-12-03 08:32:43 UTC  CROP  P08 P08_c01.jpg scan_box=250,853,566,973 size=700x266
2026-12-03 08:32:43 UTC  CROP  P10 P10_c01.jpg scan_box=904,877,1151,939 size=700x176
2026-12-03 08:32:44 UTC  CROP  P12 P12_c01.jpg scan_box=951,918,1407,1009 size=700x140
2026-12-03 08:32:44 UTC  CROP  P13 P13_c01.jpg scan_box=238,1064,565,1149 size=700x182
2026-12-03 08:32:44 UTC  CROP  P15 P15_c01.jpg scan_box=520,1382,834,1494 size=700x250
2026-12-03 08:32:44 UTC  CROP  P16 P16_c01.jpg scan_box=565,1480,712,1549 size=700x329
2026-12-03 08:32:44 UTC  CROP  P17 P17_c01.jpg scan_box=1147,1544,1423,1621 size=700x195
2026-12-03 08:32:45 UTC  CROP  P20 P20_c01.jpg scan_box=1070,1861,1294,1940 size=700x247
2026-12-03 08:32:45 UTC  CROP  P20 P20_c02.jpg scan_box=670,1937,1477,2027 size=700x78
2026-12-03 08:32:45 UTC  CROP  P21 P21_c01.jpg scan_box=554,2061,766,2145 size=700x277
2026-12-03 08:32:45 UTC  CROP  P21 P21_c02.jpg scan_box=823,2063,1044,2147 size=700x266
2026-12-03 08:32:45 UTC  CROP  P22 P22_c01.jpg scan_box=912,2174,1123,2251 size=700x255
2026-12-03 08:32:45 UTC  CROP  P23 P23_c01.jpg scan_box=463,2247,834,2313 size=700x125
2026-12-03 08:32:45 UTC  CROP  P24 P24_c01.jpg scan_box=1228,2264,1593,2340 size=700x146
2026-12-03 08:34:10 UTC  CROP  P20 P20_c03.jpg scan_box=676,1951,744,2029 size=610x700
2026-12-03 08:34:10 UTC  CROP  P20 P20_c04.jpg scan_box=1310,1939,1481,2005 size=700x270
2026-12-03 08:34:11 UTC  READINGS  places=19 letters=38 seen_sha256=b212a14b4fe4261dac3c5f55dd1b51c271c653a950e7a7cd3f3187b2f48abfb0
2026-12-03 08:36:06 UTC  APPLY  places=19 changed=8 page_sha256=f50e2c5152ed78c0f32f8d29d4ccf0ea2b4fa599d5d577d2b1e1cae39ce084fa answers_sha256=72074d9fda804c527740a51eb71fb008ac9946a91cfbec2d22b310bc02142233 unknown_commands=0
2026-12-03 08:36:06 UTC  DONE  all conditions hold
2026-12-03 08:44:40 UTC  READINGS  places=19 letters=38 seen_sha256=91446e4dabfda5ac542792b0a1b814661ab7f4fea2a815df7f8c70d07d575ae8
2026-12-03 08:44:40 UTC  APPLY  places=19 changed=8 page_sha256=f50e2c5152ed78c0f32f8d29d4ccf0ea2b4fa599d5d577d2b1e1cae39ce084fa answers_sha256=72074d9fda804c527740a51eb71fb008ac9946a91cfbec2d22b310bc02142233 unknown_commands=0
2026-12-03 08:44:40 UTC  DONE  all conditions hold
2026-12-03 08:45:12 UTC  DONE  all conditions hold
```
