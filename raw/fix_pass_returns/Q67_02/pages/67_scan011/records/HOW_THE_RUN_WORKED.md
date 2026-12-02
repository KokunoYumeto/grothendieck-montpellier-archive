# How the run worked: Q67_02_67_011

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q67_02_67_011

Page: cote 67, scan 11. Written by tools/done.py from out/progress.log, 2026-12-02 13:04:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 32 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 37 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

32 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 9 |
| open | 11 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 5 |
| SENSE | 2 |
| SKELETON | 8 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 21 |
| low | 3 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 19 |
| changed, without a close-up | 1 |
| kept, on a close-up | 13 |

Changed without a close-up: P01 (none (G01 x1.00)).

## The log

```
2026-12-02 12:27:06 UTC  PLACES  places=32 pictures=2 his=0 placed_by_map=37
2026-12-02 12:28:53 UTC  CROP  P02 P02_c01.jpg scan_box=682,17,733,73 size=638x700
2026-12-02 12:28:53 UTC  CROP  P03 P03_c01.jpg scan_box=732,27,859,78 size=700x281
2026-12-02 12:28:53 UTC  CROP  P04 P04_c01.jpg scan_box=393,68,762,125 size=700x108
2026-12-02 12:28:53 UTC  CROP  P06 P06_c01.jpg scan_box=410,110,590,163 size=700x206
2026-12-02 12:28:53 UTC  CROP  P07 P07_c01.jpg scan_box=619,105,902,162 size=700x141
2026-12-02 12:28:54 UTC  CROP  P08 P08_c01.jpg scan_box=534,146,1114,234 size=700x106
2026-12-02 12:28:54 UTC  CROP  P09 P09_c01.jpg scan_box=977,182,1034,239 size=700x700
2026-12-02 12:28:54 UTC  CROP  P11 P11_c01.jpg scan_box=1282,167,1731,231 size=700x100
2026-12-02 12:28:54 UTC  CROP  P12 P12_c01.jpg scan_box=124,225,594,287 size=700x92
2026-12-02 12:28:55 UTC  CROP  P13 P13_c01.jpg scan_box=660,228,1209,298 size=700x89
2026-12-02 12:28:55 UTC  CROP  P16 P16_c01.jpg scan_box=786,296,845,356 size=688x700
2026-12-02 12:28:55 UTC  CROP  P17 P17_c01.jpg scan_box=846,291,1007,353 size=700x270
2026-12-02 12:28:55 UTC  CROP  P18 P18_c01.jpg scan_box=635,344,1275,407 size=700x69
2026-12-02 12:29:42 UTC  CROP  P19 P19_c01.jpg scan_box=105,388,561,460 size=700x111
2026-12-02 12:29:44 UTC  CROP  P20 P20_c01.jpg scan_box=626,388,918,482 size=700x225
2026-12-02 12:29:44 UTC  CROP  P21 P21_c01.jpg scan_box=918,383,1711,469 size=700x76
2026-12-02 12:29:45 UTC  CROP  P22 P22_c01.jpg scan_box=209,450,510,514 size=700x149
2026-12-02 12:29:45 UTC  CROP  P23 P23_c01.jpg scan_box=203,520,504,578 size=700x135
2026-12-02 12:29:45 UTC  CROP  P24 P24_c01.jpg scan_box=1225,460,1700,547 size=700x128
2026-12-02 12:29:46 UTC  CROP  P25 P25_c01.jpg scan_box=240,587,666,641 size=700x89
2026-12-02 12:29:46 UTC  CROP  P26 P26_c01.jpg scan_box=735,557,837,617 size=700x412
2026-12-02 12:29:46 UTC  CROP  P27 P27_c01.jpg scan_box=880,553,1055,629 size=700x304
2026-12-02 12:29:46 UTC  CROP  P28 P28_c01.jpg scan_box=1053,543,1420,622 size=700x151
2026-12-02 12:29:47 UTC  CROP  P29 P29_c01.jpg scan_box=459,632,855,707 size=700x133
2026-12-02 12:29:47 UTC  CROP  P30 P30_c01.jpg scan_box=448,695,1105,769 size=700x79
2026-12-02 12:29:47 UTC  CROP  P31 P31_c01.jpg scan_box=197,782,632,899 size=700x188
2026-12-02 12:29:47 UTC  CROP  P31 P31_c02.jpg scan_box=602,773,1039,882 size=700x175
2026-12-02 12:29:48 UTC  CROP  P32 P32_c01.jpg scan_box=1020,790,1394,843 size=700x99
2026-12-02 12:29:48 UTC  CROP  P33 P33_c01.jpg scan_box=1105,812,1395,852 size=700x97
2026-12-02 12:29:48 UTC  CROP  P34 P34_c01.jpg scan_box=1081,841,1251,871 size=700x124
2026-12-02 12:29:48 UTC  CROP  P35 P35_c01.jpg scan_box=1083,855,1144,886 size=700x356
2026-12-02 12:29:48 UTC  CROP  P36 P36_c01.jpg scan_box=1133,858,1224,887 size=700x223
2026-12-02 12:29:49 UTC  CROP  P37 P37_c01.jpg scan_box=1201,847,1434,886 size=700x117
2026-12-02 12:31:01 UTC  CROP  P18 P18_c02.jpg scan_box=926,345,1270,403 size=700x118
2026-12-02 12:31:01 UTC  CROP  P24 P24_c02.jpg scan_box=1283,449,1617,542 size=700x195
2026-12-02 12:31:01 UTC  CROP  P28 P28_c02.jpg scan_box=1063,556,1228,621 size=700x276
2026-12-02 12:31:02 UTC  CROP  P31 P31_c03.jpg scan_box=30,793,196,890 size=700x409
2026-12-02 12:32:25 UTC  READINGS  places=32 letters=62 seen_sha256=a2499e5930663dfe7d3d8bafecb268c8607e48f87640728d6a6657e17d9c4b21
2026-12-02 12:41:41 UTC  APPLY  places=32 changed=20 page_sha256=96db9a3712005098adbf86f244192af3304f0e8d8908a4174b583f28fafb96ae answers_sha256=9e1293a67d6702d17e97311427efc3b5236b73cf1ce78562830a7d163a594f35 unknown_commands=0
2026-12-02 12:41:41 UTC  DONE  all conditions hold
2026-12-02 13:02:53 UTC  APPLY  places=32 changed=20 page_sha256=96db9a3712005098adbf86f244192af3304f0e8d8908a4174b583f28fafb96ae answers_sha256=e8f2e573965bedc4470d2cc4f5f443712a6959b8acfe83318b2a305ec043a2f5 unknown_commands=0
2026-12-02 13:02:53 UTC  DONE  all conditions hold
2026-12-02 13:04:59 UTC  DONE  all conditions hold
```
