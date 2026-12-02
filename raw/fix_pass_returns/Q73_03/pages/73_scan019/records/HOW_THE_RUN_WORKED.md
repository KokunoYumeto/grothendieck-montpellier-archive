# How the run worked: Q73_03_73_019

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q73_03_73_019

Page: cote 73, scan 19. Written by tools/done.py from out/progress.log, 2026-12-02 12:51:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 1 |
| STROKE | 15 |

| confidence | places |
|---|---|
| high | 15 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| changed, without a close-up | 1 |
| kept, on a close-up | 15 |

Changed without a close-up: X01 (none (G01 x0.88)).

## The log

```
2026-12-02 12:36:39 UTC  PLACES  places=22 pictures=4 his=0 placed_by_map=11
2026-12-02 12:38:03 UTC  CROP  P02 P02_c01.jpg scan_box=348,385,395,434 size=671x700 on=G01
2026-12-02 12:38:03 UTC  CROP  P04 P04_c01.jpg scan_box=431,239,476,279 size=700x622 on=G01
2026-12-02 12:38:03 UTC  CROP  P05 P05_c01.jpg scan_box=409,79,505,143 size=700x467 on=G01
2026-12-02 12:38:03 UTC  CROP  P06 P06_c01.jpg scan_box=498,17,557,69 size=700x617 on=G01
2026-12-02 12:38:03 UTC  CROP  P07 P07_c01.jpg scan_box=494,508,546,561 size=687x700 on=G01
2026-12-02 12:38:04 UTC  CROP  P08 P08_c01.jpg scan_box=344,455,398,516 size=620x700 on=G01
2026-12-02 12:38:04 UTC  CROP  P09 P09_c01.jpg scan_box=354,604,402,666 size=542x700 on=G01
2026-12-02 12:38:04 UTC  CROP  P10 P10_c01.jpg scan_box=283,388,338,440 size=700x662 on=G01
2026-12-02 12:38:04 UTC  CROP  P11 P11_c01.jpg scan_box=368,332,412,385 size=581x700 on=G01
2026-12-02 12:38:05 UTC  CROP  P12 P12_c01.jpg scan_box=399,260,443,305 size=684x700 on=G01
2026-12-02 12:38:05 UTC  CROP  P13 P13_c01.jpg scan_box=450,152,503,209 size=651x700 on=G01
2026-12-02 12:38:05 UTC  CROP  P14 P14_c01.jpg scan_box=431,37,480,88 size=673x700 on=G01
2026-12-02 12:38:05 UTC  CROP  P15 P15_c01.jpg scan_box=508,287,559,355 size=525x700 on=G01
2026-12-02 12:38:06 UTC  CROP  P16 P16_c01.jpg scan_box=409,450,468,500 size=700x593 on=G01
2026-12-02 12:38:06 UTC  CROP  P17 P17_c01.jpg scan_box=351,520,409,583 size=644x700 on=G01
2026-12-02 12:38:06 UTC  CROP  P20 P20_c01.jpg scan_box=1106,1059,1420,1134 size=700x167
2026-12-02 12:38:06 UTC  CROP  P21 P21_c01.jpg scan_box=219,1336,524,1439 size=700x236
2026-12-02 12:38:07 UTC  CROP  P23 P23_c01.jpg scan_box=774,1363,1334,1451 size=700x110
2026-12-02 12:38:07 UTC  CROP  P25 P25_c01.jpg scan_box=859,1618,1534,1729 size=700x115
2026-12-02 12:38:07 UTC  CROP  P26 P26_c01.jpg scan_box=1464,1764,1641,1842 size=700x308
2026-12-02 12:38:07 UTC  CROP  P27 P27_c01.jpg scan_box=231,2056,430,2161 size=700x369
2026-12-02 12:38:07 UTC  CROP  P28 P28_c01.jpg scan_box=922,2089,1242,2201 size=700x245
2026-12-02 12:39:39 UTC  READINGS  places=22 letters=43 seen_sha256=82fe06ce826af5949d8a3beb12e3e9b46751e94ec65ddd49193c4eba3581dc2d
2026-12-02 12:41:05 UTC  CROP  P19 P19_c01.jpg scan_box=1361,904,1448,990 size=700x692 on=G02
2026-12-02 12:41:05 UTC  CROP  P26 P26_c02.jpg scan_box=334,1943,673,2062 size=700x246
2026-12-02 12:41:05 UTC  CROP  P28 P28_c02.jpg scan_box=922,2100,1006,2175 size=700x625
2026-12-02 12:42:47 UTC  APPLY  places=22 changed=8 page_sha256=4125b05727b268389245ca0987a60e7099d59e8a3458123d60cb3cd0accf46bb answers_sha256=053189c1e3ac414914b23d2e6ccb9ead87370f944d19cc98c3c0effe32c50378 unknown_commands=0
2026-12-02 12:42:47 UTC  DONE  all conditions hold
2026-12-02 12:51:29 UTC  DONE  all conditions hold
```
