# How the run worked: Q19_04_19_019

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q19_04_19_019

Page: cote 19, scan 19. Written by tools/done.py from out/progress.log, 2026-12-02 09:16:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 7 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 4 |
| SENSE | 4 |
| SKELETON | 2 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 19 |
| low | 4 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 7 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:22:20 UTC  PLACES  places=26 pictures=5 his=0 placed_by_map=27
2026-12-02 08:23:42 UTC  CROP  P01 P01_c01.jpg scan_box=654,129,754,184 size=700x385
2026-12-02 08:23:42 UTC  CROP  P01 P01_c02.jpg scan_box=903,133,1009,192 size=700x390
2026-12-02 08:23:42 UTC  CROP  P02 P02_c01.jpg scan_box=440,214,498,265 size=700x616
2026-12-02 08:23:42 UTC  CROP  P05 P05_c01.jpg scan_box=619,295,750,356 size=700x326
2026-12-02 08:23:42 UTC  CROP  P05 P05_c02.jpg scan_box=989,311,1121,368 size=700x302
2026-12-02 08:23:42 UTC  CROP  P06 P06_c01.jpg scan_box=302,357,758,433 size=700x117
2026-12-02 08:23:43 UTC  CROP  P07 P07_c01.jpg scan_box=770,449,838,506 size=700x587
2026-12-02 08:23:43 UTC  CROP  P10 P10_c01.jpg scan_box=666,633,779,704 size=700x440
2026-12-02 08:23:43 UTC  CROP  P10 P10_c02.jpg scan_box=1335,643,1456,706 size=700x364
2026-12-02 08:23:43 UTC  CROP  P12 P12_c01.jpg scan_box=420,892,580,949 size=700x249
2026-12-02 08:23:43 UTC  CROP  P13 P13_c01.jpg scan_box=918,899,1078,972 size=700x319
2026-12-02 08:23:43 UTC  CROP  P13 P13_c02.jpg scan_box=1538,901,1734,978 size=700x275
2026-12-02 08:23:43 UTC  CROP  P14 P14_c01.jpg scan_box=1445,1000,1583,1071 size=700x360
2026-12-02 08:23:44 UTC  CROP  P15 P15_c01.jpg scan_box=928,1079,1197,1159 size=700x208
2026-12-02 08:23:44 UTC  CROP  P16 P16_c01.jpg scan_box=1613,1082,1706,1147 size=700x489
2026-12-02 08:23:44 UTC  CROP  P17 P17_c01.jpg scan_box=917,1178,1132,1251 size=700x238
2026-12-02 08:23:44 UTC  CROP  P18 P18_c01.jpg scan_box=1109,1132,1709,1203 size=700x83
2026-12-02 08:23:44 UTC  CROP  P19 P19_c01.jpg scan_box=1398,1280,1542,1356 size=700x369
2026-12-02 08:23:44 UTC  CROP  P20 P20_c01.jpg scan_box=937,1342,1630,1452 size=700x111
2026-12-02 08:23:45 UTC  CROP  P21 P21_c01.jpg scan_box=325,1515,958,1605 size=700x100
2026-12-02 08:23:45 UTC  CROP  P22 P22_c01.jpg scan_box=978,1801,1645,1898 size=700x102
2026-12-02 08:23:45 UTC  CROP  P23 P23_c01.jpg scan_box=1025,1894,1177,1966 size=700x332
2026-12-02 08:23:45 UTC  CROP  P24 P24_c01.jpg scan_box=1325,1995,1491,2084 size=700x375
2026-12-02 08:23:45 UTC  CROP  P25 P25_c01.jpg scan_box=764,2088,1150,2162 size=700x134
2026-12-02 08:23:45 UTC  CROP  P26 P26_c01.jpg scan_box=545,2168,642,2214 size=700x332
2026-12-02 08:23:45 UTC  CROP  P27 P27_c01.jpg scan_box=1104,2155,1209,2212 size=700x380
2026-12-02 08:24:55 UTC  READINGS  places=26 letters=50 seen_sha256=8e85fa6381d7617faf3cd1dc272c92f779eaca9460b610711788ec7fd87ced29
2026-12-02 08:26:54 UTC  APPLY  places=26 changed=15 page_sha256=b9d35d956d86708141c8d850c91796fd5f87824bf0caeed136c637a9cee4ed80 answers_sha256=85646b9a6853f88a639232dafd7a1ffa70f9c7826d6b9cc9bb4bf4fc457a2ed2 unknown_commands=0
2026-12-02 08:26:54 UTC  DONE  all conditions hold
2026-12-02 09:16:22 UTC  APPLY  places=26 changed=15 page_sha256=b9d35d956d86708141c8d850c91796fd5f87824bf0caeed136c637a9cee4ed80 answers_sha256=64ee396cbec7c3077433d1ebd9cbb072edf3917a9902a1fc3f63b0e6216dd92e unknown_commands=0
2026-12-02 09:16:22 UTC  DONE  all conditions hold
2026-12-02 09:16:49 UTC  DONE  all conditions hold
```
