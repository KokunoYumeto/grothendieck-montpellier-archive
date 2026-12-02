# How the run worked: Q134x2_17_134-2_004

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_17_134-2_004

Page: cote 134-2, scan 4. Written by tools/done.py from out/progress.log, 2026-12-02 09:09:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 10 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SKELETON | 2 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 17 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| changed, without a close-up | 1 |
| kept, on a close-up | 7 |

Changed without a close-up: X03 (none (G01 x1.00)).

## The log

```
2026-12-02 08:31:39 UTC  PLACES  places=19 pictures=9 his=0 placed_by_map=22
2026-12-02 08:33:32 UTC  CROP  P02 P02_c01.jpg scan_box=302,426,355,472 size=700x608
2026-12-02 08:33:32 UTC  CROP  P04 P04_c01.jpg scan_box=296,603,356,654 size=700x595
2026-12-02 08:33:32 UTC  CROP  P05 P05_c01.jpg scan_box=297,680,375,725 size=700x404
2026-12-02 08:33:32 UTC  CROP  P06 P06_c01.jpg scan_box=302,822,374,872 size=700x486
2026-12-02 08:33:32 UTC  CROP  P07 P07_c01.jpg scan_box=458,956,739,1001 size=700x112
2026-12-02 08:33:32 UTC  CROP  P09 P09_c01.jpg scan_box=233,1062,436,1121 size=700x203
2026-12-02 08:33:33 UTC  CROP  P11 P11_c01.jpg scan_box=288,1151,444,1199 size=700x215
2026-12-02 08:33:33 UTC  CROP  P12 P12_c01.jpg scan_box=458,1241,575,1291 size=700x299
2026-12-02 08:33:33 UTC  CROP  P15 P15_c01.jpg scan_box=289,1421,455,1468 size=700x198
2026-12-02 08:33:33 UTC  CROP  P16 P16_c01.jpg scan_box=289,1455,456,1501 size=700x193
2026-12-02 08:33:33 UTC  CROP  P17 P17_c01.jpg scan_box=995,1438,1096,1495 size=700x395
2026-12-02 08:33:33 UTC  CROP  P18 P18_c01.jpg scan_box=1081,1441,1512,1495 size=700x88
2026-12-02 08:33:33 UTC  CROP  P19 P19_c01.jpg scan_box=1458,1487,1673,1538 size=700x166
2026-12-02 08:33:34 UTC  CROP  P21 P21_c01.jpg scan_box=1502,1736,1673,1783 size=700x192
2026-12-02 08:33:34 UTC  CROP  P22 P22_c01.jpg scan_box=307,1902,387,1964 size=700x542
2026-12-02 08:33:34 UTC  CROP  P23 P23_c01.jpg scan_box=1210,3,1687,364 size=700x530 on=page.jpg
2026-12-02 08:33:34 UTC  CROP  P24 P24_c01.jpg scan_box=8,811,357,1012 size=700x403 on=page.jpg
2026-12-02 08:33:34 UTC  CROP  P25 P25_c01.jpg scan_box=46,1110,178,1174 size=700x339 on=G06
2026-12-02 08:33:35 UTC  CROP  P26 P26_c01.jpg scan_box=60,1245,206,1306 size=700x292 on=G06
2026-12-02 08:34:36 UTC  CROP  P23 P23_c02.jpg scan_box=1390,55,1515,132 size=700x431 on=page.jpg
2026-12-02 08:35:11 UTC  READINGS  places=19 letters=35 seen_sha256=34d8b65f2f388fe8e22c3b10018057950bbdf3138d6f8233012c2108b8256897
2026-12-02 08:36:29 UTC  CROP  X01 X01_c01.jpg scan_box=1470,920,1658,1008 size=700x328 on=G05
2026-12-02 08:36:29 UTC  CROP  X02 X02_c01.jpg scan_box=1554,1065,1691,1159 size=700x480 on=G06
2026-12-02 08:38:08 UTC  APPLY  places=19 changed=13 page_sha256=88df59f56c731b2bff54b39ddd9faaed9cdc38015f3a42993c08014717def542 answers_sha256=bb0859c4131b2b347ca8467d12d9e10e62bcacb092cad2d1731af7bc599c5a4d unknown_commands=1
2026-12-02 08:38:08 UTC  DONE  all conditions hold
2026-12-02 08:39:03 UTC  DONE  all conditions hold
2026-12-02 09:08:10 UTC  APPLY  places=19 changed=15 page_sha256=8542aa7f0f3e786a07e1f1861ea28b883f9271d1d569b4d764a62502eb5f0b80 answers_sha256=4298215c060e660f77ac3badb206c81675f27997c3656710762c88af10e73936 unknown_commands=1
2026-12-02 09:08:10 UTC  DONE  all conditions hold
2026-12-02 09:09:34 UTC  DONE  all conditions hold
```
