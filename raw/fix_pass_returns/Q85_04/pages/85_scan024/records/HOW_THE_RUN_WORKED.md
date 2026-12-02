# How the run worked: Q85_04_85_024

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q85_04_85_024

Page: cote 85, scan 24. Written by tools/done.py from out/progress.log, 2026-12-02 09:19:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 3 |
| SKELETON | 3 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 17 |
| medium | 5 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 18 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:04:01 UTC  PLACES  places=22 pictures=6 his=0 placed_by_map=27
2026-12-02 09:05:32 UTC  CROP  P01 P01_c01.jpg scan_box=390,76,579,147 size=700x263
2026-12-02 09:05:32 UTC  CROP  P02 P02_c01.jpg scan_box=570,77,925,153 size=700x150
2026-12-02 09:05:33 UTC  CROP  P03 P03_c01.jpg scan_box=917,77,1110,160 size=700x301
2026-12-02 09:05:33 UTC  CROP  P04 P04_c01.jpg scan_box=202,181,271,240 size=700x599
2026-12-02 09:05:33 UTC  CROP  P05 P05_c01.jpg scan_box=827,175,1230,257 size=700x142
2026-12-02 09:05:33 UTC  CROP  P07 P07_c01.jpg scan_box=650,244,865,330 size=700x280
2026-12-02 09:05:33 UTC  CROP  P08 P08_c01.jpg scan_box=1203,265,1353,337 size=700x336
2026-12-02 09:05:33 UTC  CROP  P09 P09_c01.jpg scan_box=722,355,944,471 size=700x366
2026-12-02 09:05:34 UTC  CROP  P09 P09_c02.jpg scan_box=1114,354,1341,469 size=700x355
2026-12-02 09:05:34 UTC  CROP  P10 P10_c01.jpg scan_box=909,484,1031,555 size=700x407
2026-12-02 09:05:34 UTC  CROP  P11 P11_c01.jpg scan_box=992,524,1546,589 size=700x82
2026-12-02 09:05:34 UTC  CROP  P13 P13_c01.jpg scan_box=900,859,969,935 size=636x700
2026-12-02 09:05:34 UTC  CROP  P14 P14_c01.jpg scan_box=1050,859,1311,946 size=700x233
2026-12-02 09:05:34 UTC  CROP  P16 P16_c01.jpg scan_box=227,1190,1014,1288 size=700x87
2026-12-02 09:05:35 UTC  CROP  P17 P17_c01.jpg scan_box=178,1361,944,1454 size=700x85
2026-12-02 09:05:35 UTC  CROP  P18 P18_c01.jpg scan_box=494,1403,598,1455 size=700x350
2026-12-02 09:05:35 UTC  CROP  P21 P21_c01.jpg scan_box=207,1471,795,1535 size=700x76
2026-12-02 09:05:35 UTC  CROP  P22 P22_c01.jpg scan_box=492,1766,798,1842 size=700x174
2026-12-02 09:05:35 UTC  CROP  P23 P23_c01.jpg scan_box=869,1718,1272,1792 size=700x129
2026-12-02 09:05:36 UTC  CROP  P24 P24_c01.jpg scan_box=217,1946,356,2015 size=700x347
2026-12-02 09:05:36 UTC  CROP  P25 P25_c01.jpg scan_box=230,2127,580,2222 size=700x190
2026-12-02 09:05:36 UTC  CROP  P26 P26_c01.jpg scan_box=1061,2194,1181,2285 size=700x531
2026-12-02 09:05:36 UTC  CROP  P28 P28_c01.jpg scan_box=3,1432,307,2020 size=362x700 on=page.jpg
2026-12-02 09:06:31 UTC  CROP  P23 P23_c02.jpg scan_box=1247,1717,1638,1789 size=700x129
2026-12-02 09:07:44 UTC  READINGS  places=22 letters=43 seen_sha256=c4b3b774798720d87b4367db75115af9913b4f557ff3cdfa71b2441bc4a52164
2026-12-02 09:09:52 UTC  CROP  P08 P08_c02.jpg scan_box=1207,252,1441,342 size=700x269
2026-12-02 09:09:52 UTC  CROP  X01 X01_c01.jpg scan_box=213,240,650,330 size=700x144 on=G01
2026-12-02 09:11:29 UTC  CROP  P16 P16_c02.jpg scan_box=1335,1185,1637,1268 size=700x192
2026-12-02 09:15:09 UTC  APPLY  places=22 changed=4 page_sha256=14b9e62ae67b6fd3e482a670a28ac9c19ed9005ff512c6b41655f7bf6b95f2b9 answers_sha256=e0b57673102dd5a2f6a44bfeb04896ab547569245962db62c175acaf3119a44f unknown_commands=0
2026-12-02 09:15:09 UTC  DONE  all conditions hold
2026-12-02 09:16:47 UTC  APPLY  places=22 changed=5 page_sha256=68d183873eeb58372245784a215f0778e717a48598dee3572abd922a3dc07967 answers_sha256=d2126da958b710a69caa1cffb1faf3290fd8657f765861795e1dbdc67e573915 unknown_commands=0
2026-12-02 09:16:47 UTC  DONE  all conditions hold
2026-12-02 09:19:41 UTC  DONE  all conditions hold
```
