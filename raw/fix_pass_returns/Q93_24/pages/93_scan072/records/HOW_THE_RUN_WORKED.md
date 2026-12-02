# How the run worked: Q93_24_93_072

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_24_93_072

Page: cote 93, scan 72. Written by tools/done.py from out/progress.log, 2026-12-02 09:12:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 34 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 36 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

34 places listed.

| by choice | places |
|---|---|
| a letter | 19 |
| mine | 6 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 10 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 15 |

| confidence | places |
|---|---|
| high | 22 |
| low | 4 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 22 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:32:19 UTC  PLACES  places=34 pictures=6 his=0 placed_by_map=36
2026-12-02 08:34:25 UTC  CROP  P02 P02_c01.jpg scan_box=1083,33,1165,120 size=660x700
2026-12-02 08:34:25 UTC  CROP  P03 P03_c01.jpg scan_box=1146,39,1247,135 size=700x665
2026-12-02 08:34:26 UTC  CROP  P04 P04_c01.jpg scan_box=194,184,307,251 size=700x415
2026-12-02 08:34:26 UTC  CROP  P05 P05_c01.jpg scan_box=336,183,518,254 size=700x273
2026-12-02 08:34:26 UTC  CROP  P07 P07_c01.jpg scan_box=815,375,997,437 size=700x238
2026-12-02 08:34:26 UTC  CROP  P08 P08_c01.jpg scan_box=1009,411,1448,493 size=700x131
2026-12-02 08:34:26 UTC  CROP  P09 P09_c01.jpg scan_box=614,497,879,567 size=700x185
2026-12-02 08:34:27 UTC  CROP  P09 P09_c02.jpg scan_box=933,493,1222,566 size=700x177
2026-12-02 08:34:27 UTC  CROP  P10 P10_c01.jpg scan_box=271,570,529,634 size=700x174
2026-12-02 08:34:27 UTC  CROP  P11 P11_c01.jpg scan_box=649,651,863,718 size=700x219
2026-12-02 08:34:27 UTC  CROP  P12 P12_c01.jpg scan_box=1031,609,1493,670 size=700x92
2026-12-02 08:34:27 UTC  CROP  P13 P13_c01.jpg scan_box=1058,662,1462,704 size=700x73
2026-12-02 08:34:27 UTC  CROP  P14 P14_c01.jpg scan_box=775,698,1050,750 size=700x132
2026-12-02 08:34:28 UTC  CROP  P15 P15_c01.jpg scan_box=217,731,1158,800 size=700x51
2026-12-02 08:34:28 UTC  CROP  P16 P16_c01.jpg scan_box=372,801,697,880 size=700x170
2026-12-02 08:34:28 UTC  CROP  P17 P17_c01.jpg scan_box=259,853,809,915 size=700x79
2026-12-02 08:34:28 UTC  CROP  P18 P18_c01.jpg scan_box=564,883,1369,962 size=700x69
2026-12-02 08:34:59 UTC  CROP  P19 P19_c01.jpg scan_box=983,964,1249,1036 size=700x189
2026-12-02 08:34:59 UTC  CROP  P20 P20_c01.jpg scan_box=1266,968,1483,1035 size=700x216
2026-12-02 08:34:59 UTC  CROP  P21 P21_c01.jpg scan_box=203,1121,283,1184 size=700x551
2026-12-02 08:35:00 UTC  CROP  P22 P22_c01.jpg scan_box=501,1121,658,1181 size=700x268
2026-12-02 08:35:00 UTC  CROP  P24 P24_c01.jpg scan_box=742,1215,984,1318 size=700x298
2026-12-02 08:35:00 UTC  CROP  P26 P26_c01.jpg scan_box=565,1330,715,1420 size=700x420
2026-12-02 08:35:00 UTC  CROP  P27 P27_c01.jpg scan_box=709,1520,1359,1649 size=700x139
2026-12-02 08:35:00 UTC  CROP  P28 P28_c01.jpg scan_box=347,1716,608,1793 size=700x207
2026-12-02 08:35:01 UTC  CROP  P29 P29_c01.jpg scan_box=667,1770,763,1829 size=700x430
2026-12-02 08:35:01 UTC  CROP  P30 P30_c01.jpg scan_box=754,1769,819,1828 size=700x635
2026-12-02 08:35:01 UTC  CROP  P34 P34_c01.jpg scan_box=404,2046,684,2106 size=700x150
2026-12-02 08:35:01 UTC  CROP  P36 P36_c01.jpg scan_box=1027,2142,1120,2198 size=700x422
2026-12-02 08:35:55 UTC  CROP  P37 P37_c01.jpg scan_box=18,14,129,426 size=189x700
2026-12-02 08:35:55 UTC  CROP  P38 P38_c01.jpg scan_box=14,440,228,1110 size=224x700
2026-12-02 08:35:56 UTC  CROP  P38 P38_c02.jpg scan_box=128,14,232,511 size=146x700
2026-12-02 08:35:56 UTC  CROP  P39 P39_c01.jpg scan_box=18,1117,154,1830 size=134x700
2026-12-02 08:35:57 UTC  CROP  P40 P40_c01.jpg scan_box=18,1837,202,2201 size=354x700
2026-12-02 08:35:57 UTC  CROP  P30 P30_c02.jpg scan_box=734,1774,818,1820 size=700x383
2026-12-02 08:35:58 UTC  CROP  P20 P20_c02.jpg scan_box=1310,942,1475,1004 size=700x263
2026-12-02 08:39:14 UTC  READINGS  places=34 letters=65 seen_sha256=a339f9ab673999f5af75a9211f61e5a52b883ab8a2393c66f130d968ad177b80
2026-12-02 08:41:27 UTC  CROP  P16 P16_c02.jpg scan_box=462,804,569,874 size=700x458
2026-12-02 08:41:27 UTC  CROP  P37 P37_c02.jpg scan_box=77,455,143,757 size=153x700
2026-12-02 08:41:27 UTC  CROP  P38 P38_c03.jpg scan_box=22,180,125,415 size=307x700
2026-12-02 08:44:28 UTC  APPLY  places=34 changed=11 page_sha256=b82e76375b5a019a595b47bec4643afdd059caf00ad27313420894ebaf9e4ea7 answers_sha256=f6feed3e1e37fffa5d386db867a39d463f5ad3d356434101074257cadb13d9d2 unknown_commands=0
2026-12-02 08:44:29 UTC  DONE  all conditions hold
2026-12-02 09:12:29 UTC  DONE  all conditions hold
```
