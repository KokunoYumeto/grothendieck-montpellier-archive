# How the run worked: Q93_36_93_231

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_36_93_231

Page: cote 93, scan 231. Written by tools/done.py from out/progress.log, 2026-12-02 13:29:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 9 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:52:45 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=12
2026-12-02 12:53:52 UTC  CROP  P01 P01_c01.jpg scan_box=355,202,677,294 size=700x200
2026-12-02 12:53:53 UTC  CROP  P02 P02_c01.jpg scan_box=794,277,924,362 size=700x458
2026-12-02 12:53:53 UTC  CROP  P03 P03_c01.jpg scan_box=558,540,701,629 size=700x436
2026-12-02 12:53:54 UTC  CROP  P03 P03_c02.jpg scan_box=1186,505,1380,608 size=700x372
2026-12-02 12:53:55 UTC  CROP  P04 P04_c01.jpg scan_box=580,736,726,819 size=700x398
2026-12-02 12:53:55 UTC  CROP  P06 P06_c01.jpg scan_box=331,1297,764,1382 size=700x137
2026-12-02 12:53:56 UTC  CROP  P07 P07_c01.jpg scan_box=548,1402,736,1466 size=700x238
2026-12-02 12:53:57 UTC  CROP  P07 P07_c02.jpg scan_box=1025,1437,1332,1533 size=700x219
2026-12-02 12:53:57 UTC  CROP  P08 P08_c01.jpg scan_box=599,1676,799,1743 size=700x234
2026-12-02 12:53:58 UTC  CROP  P11 P11_c01.jpg scan_box=1078,1983,1225,2047 size=700x305
2026-12-02 12:53:59 UTC  CROP  P12 P12_c01.jpg scan_box=1178,1990,1312,2047 size=700x298
2026-12-02 12:53:59 UTC  CROP  P13 P13_c01.jpg scan_box=208,209,273,419 size=217x700 on=G01
2026-12-02 12:54:01 UTC  CROP  P14 P14_c01.jpg scan_box=1481,198,1660,343 size=700x567 on=G01
2026-12-02 12:54:36 UTC  CROP  P08 P08_c02.jpg scan_box=595,1551,716,1598 size=700x272
2026-12-02 12:54:36 UTC  CROP  P04 P04_c02.jpg scan_box=798,695,973,749 size=700x216
2026-12-02 12:55:09 UTC  READINGS  places=11 letters=21 seen_sha256=7da62610279938f754cf7e337f9ead58368e21949914ceab7d3da5e829b742f0
2026-12-02 12:56:03 UTC  CROP  X01 X01_c01.jpg scan_box=1507,231,1640,300 size=700x363 on=G01
2026-12-02 12:58:29 UTC  APPLY  places=11 changed=9 page_sha256=e453f96b45bccf9ecd9b1a4c234482a8b78c41c1a126c896d03c84b9ec5f47d2 answers_sha256=8f22beacec11774332852cc332f747c7cf461658a8d550c2857cb396d360d6ca unknown_commands=0
2026-12-02 12:58:30 UTC  DONE  all conditions hold
2026-12-02 13:29:02 UTC  DONE  all conditions hold
```
