# How the run worked: Q89_01_89_005

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q89_01_89_005

Page: cote 89, scan 5. Written by tools/done.py from out/progress.log, 2026-12-02 09:53:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 6 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 4 |
| SENSE | 3 |
| SKELETON | 8 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 21 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 15 |
| kept, without a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:18:48 UTC  PLACES  places=27 pictures=5 his=0 placed_by_map=33
2026-12-02 09:20:16 UTC  CROP  P04 P04_c01.jpg scan_box=1284,198,1345,264 size=647x700
2026-12-02 09:20:17 UTC  CROP  P05 P05_c01.jpg scan_box=778,294,912,372 size=700x407
2026-12-02 09:20:17 UTC  CROP  P07 P07_c01.jpg scan_box=533,428,760,501 size=700x225
2026-12-02 09:20:17 UTC  CROP  P08 P08_c01.jpg scan_box=307,568,557,668 size=700x280
2026-12-02 09:20:18 UTC  CROP  P09 P09_c01.jpg scan_box=254,617,578,721 size=700x225
2026-12-02 09:20:18 UTC  CROP  P14 P14_c01.jpg scan_box=1525,653,1669,765 size=700x544
2026-12-02 09:20:18 UTC  CROP  P15 P15_c01.jpg scan_box=806,788,990,869 size=700x308
2026-12-02 09:20:19 UTC  CROP  P16 P16_c01.jpg scan_box=669,878,946,980 size=700x258
2026-12-02 09:20:19 UTC  CROP  P16 P16_c02.jpg scan_box=1076,867,1392,987 size=700x266
2026-12-02 09:20:20 UTC  CROP  P17 P17_c01.jpg scan_box=734,961,1125,1084 size=700x220
2026-12-02 09:20:20 UTC  CROP  P18 P18_c01.jpg scan_box=1277,965,1584,1054 size=700x203
2026-12-02 09:20:20 UTC  CROP  P20 P20_c01.jpg scan_box=1300,1070,1421,1163 size=700x538
2026-12-02 09:20:21 UTC  CROP  P25 P25_c01.jpg scan_box=1178,1249,1522,1406 size=700x319
2026-12-02 09:20:21 UTC  CROP  P26 P26_c01.jpg scan_box=856,1344,1671,1489 size=700x125
2026-12-02 09:20:22 UTC  CROP  P27 P27_c01.jpg scan_box=230,1818,682,1924 size=700x164
2026-12-02 09:20:22 UTC  CROP  P28 P28_c01.jpg scan_box=639,1905,705,1974 size=670x700
2026-12-02 09:20:22 UTC  CROP  P29 P29_c01.jpg scan_box=1262,1862,1661,1975 size=700x198
2026-12-02 09:20:23 UTC  CROP  P30 P30_c01.jpg scan_box=806,2087,935,2160 size=700x396
2026-12-02 09:20:23 UTC  CROP  P31 P31_c01.jpg scan_box=1539,2039,1667,2159 size=700x656
2026-12-02 09:20:24 UTC  CROP  P32 P32_c01.jpg scan_box=236,2172,336,2288 size=603x700
2026-12-02 09:20:24 UTC  CROP  P33 P33_c01.jpg scan_box=846,2166,1029,2265 size=700x379
2026-12-02 09:20:24 UTC  CROP  P34 P34_c01.jpg scan_box=11,176,316,540 size=587x700 on=page.jpg
2026-12-02 09:20:25 UTC  CROP  P35 P35_c01.jpg scan_box=11,456,619,984 size=700x608 on=page.jpg
2026-12-02 09:20:25 UTC  CROP  P35 P35_c02.jpg scan_box=7,828,479,1365 size=615x700 on=page.jpg
2026-12-02 09:20:25 UTC  CROP  P35 P35_c03.jpg scan_box=7,1200,376,1821 size=416x700 on=page.jpg
2026-12-02 09:21:24 UTC  CROP  P08 P08_c02.jpg scan_box=379,514,538,609 size=700x418
2026-12-02 09:21:24 UTC  CROP  P14 P14_c02.jpg scan_box=212,802,315,902 size=700x680
2026-12-02 09:21:25 UTC  CROP  P26 P26_c02.jpg scan_box=856,1352,1323,1444 size=700x138
2026-12-02 09:23:44 UTC  READINGS  places=27 letters=51 seen_sha256=c483770fd7900be14fc1a6ee0498f5417e5b50acd4daaa18dad6bbb085ffde4c
2026-12-02 09:24:50 UTC  CROP  P14 P14_c03.jpg scan_box=224,791,447,936 size=700x455
2026-12-02 09:29:59 UTC  APPLY  places=27 changed=7 page_sha256=d80f29fc32b02ff63ce0c4287f9827b6b1ce58c63f2e9de047313f928da9d9d5 answers_sha256=ba502b6c768b55581165a76dbf14d594805d4b19566b9905fe0194927fa65953 unknown_commands=0
2026-12-02 09:30:00 UTC  DONE  all conditions hold
2026-12-02 09:48:32 UTC  DONE  all conditions hold
2026-12-02 09:53:35 UTC  DONE  all conditions hold
```
