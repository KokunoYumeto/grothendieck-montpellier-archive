# How the run worked: Q18_05_18_021

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q18_05_18_021

Page: cote 18, scan 21. Written by tools/done.py from out/progress.log, 2026-12-02 10:00:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| changed, without a close-up | 1 |
| kept, on a close-up | 2 |
| kept, without a close-up | 2 |

Changed without a close-up: P07 (none (G03 x0.91)).

## The log

```
2026-12-02 09:49:27 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=13
2026-12-02 09:51:17 UTC  CROP  P01 P01_c01.jpg scan_box=496,418,565,509 size=531x700
2026-12-02 09:51:17 UTC  CROP  P01 P01_c02.jpg scan_box=454,635,587,719 size=700x442
2026-12-02 09:51:17 UTC  CROP  P01 P01_c03.jpg scan_box=980,494,1147,573 size=700x331
2026-12-02 09:51:17 UTC  CROP  P04 P04_c01.jpg scan_box=605,927,710,991 size=700x427
2026-12-02 09:51:17 UTC  CROP  P04 P04_c02.jpg scan_box=720,1113,924,1196 size=700x285
2026-12-02 09:51:18 UTC  CROP  P05 P05_c01.jpg scan_box=418,1242,510,1294 size=700x396
2026-12-02 09:51:18 UTC  CROP  P06 P06_c01.jpg scan_box=372,1391,494,1468 size=700x442
2026-12-02 09:51:18 UTC  CROP  P08 P08_c01.jpg scan_box=422,1479,821,1568 size=700x156
2026-12-02 09:51:18 UTC  CROP  P09 P09_c01.jpg scan_box=867,1484,1037,1545 size=700x251
2026-12-02 09:51:18 UTC  CROP  P10 P10_c01.jpg scan_box=327,1600,504,1680 size=700x316
2026-12-02 09:51:18 UTC  CROP  P11 P11_c01.jpg scan_box=328,1670,495,1741 size=700x298
2026-12-02 09:51:19 UTC  CROP  P12 P12_c01.jpg scan_box=486,1686,538,1735 size=700x660
2026-12-02 09:51:19 UTC  CROP  P13 P13_c01.jpg scan_box=277,1813,556,1984 size=700x429 on=page.jpg
2026-12-02 09:51:19 UTC  CROP  P13 P13_c02.jpg scan_box=696,1741,855,1819 size=700x343
2026-12-02 09:51:19 UTC  CROP  P13 P13_c03.jpg scan_box=545,1866,830,2031 size=700x405
2026-12-02 09:51:19 UTC  CROP  P13 P13_c04.jpg scan_box=1296,1861,1585,1938 size=700x187
2026-12-02 09:53:22 UTC  READINGS  places=12 letters=21 seen_sha256=428709cbc68d821e290f9af3c5124a25f585bac97b0377af3fe1bebd4c552382
2026-12-02 09:55:58 UTC  CROP  X02 X02_c01.jpg scan_box=314,1480,630,1566 size=700x191 on=G03
2026-12-02 09:57:51 UTC  APPLY  places=12 changed=10 page_sha256=70d6d0fd33abc61495938ad2d79b4a7bade61d61e2f436b98f50bc1ae260d2c4 answers_sha256=8b165a13b7e87edbf83c66472b1f60e3f96090240df2c24e0fc3201a2a53971d unknown_commands=0
2026-12-02 09:57:51 UTC  DONE  all conditions hold
2026-12-02 10:00:33 UTC  DONE  all conditions hold
```
