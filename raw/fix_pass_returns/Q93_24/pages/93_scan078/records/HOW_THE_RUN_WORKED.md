# How the run worked: Q93_24_93_078

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_24_93_078

Page: cote 93, scan 78. Written by tools/done.py from out/progress.log, 2026-12-02 09:12:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 7 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 13 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:05:48 UTC  PLACES  places=16 pictures=4 his=0 placed_by_map=19
2026-12-02 09:06:48 UTC  CROP  P01 P01_c01.jpg scan_box=394,66,989,134 size=700x80
2026-12-02 09:06:48 UTC  CROP  P01 P01_c02.jpg scan_box=497,117,777,182 size=700x162
2026-12-02 09:06:48 UTC  CROP  P02 P02_c01.jpg scan_box=486,167,734,249 size=700x231
2026-12-02 09:06:48 UTC  CROP  P04 P04_c01.jpg scan_box=1013,177,1159,268 size=700x436
2026-12-02 09:06:49 UTC  CROP  P05 P05_c01.jpg scan_box=1235,193,1484,277 size=700x236
2026-12-02 09:06:49 UTC  CROP  P06 P06_c01.jpg scan_box=531,337,739,424 size=700x293
2026-12-02 09:06:49 UTC  CROP  P07 P07_c01.jpg scan_box=635,522,721,591 size=700x562
2026-12-02 09:06:49 UTC  CROP  P08 P08_c01.jpg scan_box=633,725,757,789 size=700x361
2026-12-02 09:06:49 UTC  CROP  P10 P10_c01.jpg scan_box=613,1139,796,1228 size=700x340
2026-12-02 09:06:49 UTC  CROP  P12 P12_c01.jpg scan_box=405,1485,774,1571 size=700x163
2026-12-02 09:06:50 UTC  CROP  P13 P13_c01.jpg scan_box=447,1597,536,1663 size=700x519
2026-12-02 09:06:50 UTC  CROP  P14 P14_c01.jpg scan_box=907,1621,1014,1686 size=700x425
2026-12-02 09:06:50 UTC  CROP  P15 P15_c01.jpg scan_box=550,1696,965,1827 size=700x221
2026-12-02 09:06:50 UTC  CROP  P16 P16_c01.jpg scan_box=782,1824,1039,1911 size=700x237
2026-12-02 09:06:50 UTC  CROP  P17 P17_c01.jpg scan_box=541,1908,728,2022 size=700x427
2026-12-02 09:06:50 UTC  CROP  P17 P17_c02.jpg scan_box=902,1899,1428,1996 size=700x129
2026-12-02 09:06:50 UTC  CROP  P18 P18_c01.jpg scan_box=650,2007,987,2087 size=700x166
2026-12-02 09:06:51 UTC  CROP  P19 P19_c01.jpg scan_box=588,2059,1121,2168 size=700x143 on=page.jpg
2026-12-02 09:06:51 UTC  CROP  P19 P19_c02.jpg scan_box=629,2141,1125,2216 size=700x106 on=page.jpg
2026-12-02 09:06:51 UTC  CROP  P19 P19_c03.jpg scan_box=450,2145,663,2223 size=700x256 on=page.jpg
2026-12-02 09:08:11 UTC  CROP  P09 P09_c01.jpg scan_box=596,928,753,1138 size=523x700
2026-12-02 09:08:11 UTC  CROP  P11 P11_c01.jpg scan_box=602,1228,753,1468 size=440x700
2026-12-02 09:08:11 UTC  CROP  P11 P11_c02.jpg scan_box=1128,1263,1388,1412 size=700x401
2026-12-02 09:08:11 UTC  CROP  P06 P06_c02.jpg scan_box=735,338,1019,429 size=700x224
2026-12-02 09:08:12 UTC  READINGS  places=16 letters=30 seen_sha256=4f5e1e80802b0374082b79a9f26140dcf14ddf9c45c5d5fa7e53fb6d25968a27
2026-12-02 09:09:42 UTC  CROP  P08 P08_c02.jpg scan_box=681,733,980,834 size=700x236 on=page.jpg
2026-12-02 09:09:42 UTC  CROP  P18 P18_c02.jpg scan_box=864,2014,964,2083 size=700x483
2026-12-02 09:11:12 UTC  APPLY  places=16 changed=11 page_sha256=afc6d70fe78852ce0013efe240ee20bd513542e394bf83eaef8a80930fb10488 answers_sha256=f89aaa2e54fd537f60d9811840fa72c80ea0bd073ab93151b35238d2861e789a unknown_commands=0
2026-12-02 09:11:12 UTC  DONE  all conditions hold
2026-12-02 09:12:29 UTC  DONE  all conditions hold
```
