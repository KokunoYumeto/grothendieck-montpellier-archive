# How the run worked: Q31_13_31_013

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q31_13_31_013

Page: cote 31, scan 13. Written by tools/done.py from out/progress.log, 2026-12-02 12:58:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 15 |
| low | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 10 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:21:29 UTC  PLACES  places=17 pictures=4 his=0 placed_by_map=21
2026-12-02 12:22:49 UTC  CROP  P01 P01_c01.jpg scan_box=687,62,751,120 size=700x634
2026-12-02 12:22:50 UTC  CROP  P03 P03_c01.jpg scan_box=450,262,667,337 size=700x242
2026-12-02 12:22:50 UTC  CROP  P05 P05_c01.jpg scan_box=636,367,761,446 size=700x442
2026-12-02 12:22:50 UTC  CROP  P06 P06_c01.jpg scan_box=447,531,870,642 size=700x184
2026-12-02 12:22:50 UTC  CROP  P09 P09_c01.jpg scan_box=661,733,981,832 size=700x217
2026-12-02 12:22:50 UTC  CROP  P12 P12_c01.jpg scan_box=789,836,1080,939 size=700x248
2026-12-02 12:22:51 UTC  CROP  P13 P13_c01.jpg scan_box=727,912,1152,1079 size=700x275
2026-12-02 12:22:51 UTC  CROP  P14 P14_c01.jpg scan_box=221,1090,332,1170 size=700x505
2026-12-02 12:22:51 UTC  CROP  P15 P15_c01.jpg scan_box=467,1083,906,1192 size=700x174
2026-12-02 12:22:51 UTC  CROP  P16 P16_c01.jpg scan_box=912,1069,1241,1166 size=700x206
2026-12-02 12:22:51 UTC  CROP  P17 P17_c01.jpg scan_box=1293,1074,1436,1161 size=700x426
2026-12-02 12:22:52 UTC  CROP  P19 P19_c01.jpg scan_box=215,1296,494,1406 size=700x276
2026-12-02 12:22:52 UTC  CROP  P19 P19_c02.jpg scan_box=791,1286,1062,1378 size=700x238
2026-12-02 12:22:52 UTC  CROP  P20 P20_c01.jpg scan_box=703,1426,1014,1495 size=700x155
2026-12-02 12:22:52 UTC  CROP  P21 P21_c01.jpg scan_box=1003,1618,1245,1739 size=700x350
2026-12-02 12:22:53 UTC  CROP  P21 P21_c02.jpg scan_box=696,1739,1027,1950 size=700x446
2026-12-02 12:22:53 UTC  CROP  P21 P21_c03.jpg scan_box=1208,1848,1507,1956 size=700x253
2026-12-02 12:24:10 UTC  CROP  P09 P09_c02.jpg scan_box=1010,724,1596,843 size=700x142
2026-12-02 12:24:11 UTC  CROP  P13 P13_c02.jpg scan_box=230,956,560,1074 size=700x250
2026-12-02 12:24:11 UTC  CROP  P21 P21_c04.jpg scan_box=391,1515,647,1645 size=700x355
2026-12-02 12:24:11 UTC  CROP  P21 P21_c05.jpg scan_box=928,1514,1364,1634 size=700x193
2026-12-02 12:25:33 UTC  READINGS  places=17 letters=34 seen_sha256=f233ace14256e5164ab1f329adffd294a389dd5318fa3f5933572f5d2012fb06
2026-12-02 12:26:58 UTC  CROP  P09 P09_c03.jpg scan_box=441,722,675,828 size=700x317
2026-12-02 12:29:02 UTC  APPLY  places=17 changed=4 page_sha256=6496598e6cf964191715ac7e89f7fb1ba5dbe333996bba4029070cdd4bce418e answers_sha256=f7d7bbf22c1a7cccb5c2375cf74d9c2eccd1c27505a16e20b4651e02028fd126 unknown_commands=0
2026-12-02 12:29:02 UTC  DONE  all conditions hold
2026-12-02 12:58:10 UTC  DONE  all conditions hold
```
