# How the run worked: Q156x5s_04_156-5_030

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x5s_04_156-5_030

Page: cote 156-5, scan 30. Written by tools/done.py from out/progress.log, 2026-12-02 16:37:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 9 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 3 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| low | 4 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 16:01:49 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=29
2026-12-02 16:04:14 UTC  CROP  P02 P02_c01.jpg scan_box=404,199,588,420 size=583x700 on=G01
2026-12-02 16:04:14 UTC  CROP  P02 P02_c02.jpg scan_box=702,205,1107,414 size=700x361 on=G01
2026-12-02 16:04:14 UTC  CROP  P03 P03_c01.jpg scan_box=645,404,963,481 size=700x169 on=G01
2026-12-02 16:04:14 UTC  CROP  P06 P06_c01.jpg scan_box=285,623,385,704 size=700x567 on=G02
2026-12-02 16:04:14 UTC  CROP  P10 P10_c01.jpg scan_box=1483,626,1679,728 size=700x364 on=G02
2026-12-02 16:04:14 UTC  CROP  P12 P12_c01.jpg scan_box=1479,716,1596,805 size=700x532 on=G02
2026-12-02 16:04:15 UTC  CROP  P14 P14_c01.jpg scan_box=926,842,1069,930 size=700x431 on=G02
2026-12-02 16:04:15 UTC  CROP  P22 P22_c01.jpg scan_box=1281,1152,1415,1224 size=700x376 on=G03
2026-12-02 16:04:15 UTC  CROP  P32 P32_c01.jpg scan_box=791,2130,1254,2238 size=700x163 on=G05
2026-12-02 16:04:15 UTC  CROP  P33 P33_c01.jpg scan_box=1370,2168,1626,2272 size=700x284 on=G05
2026-12-02 16:04:15 UTC  CROP  P36 P36_c01.jpg scan_box=1172,298,1671,423 size=700x175 on=page.jpg
2026-12-02 16:04:15 UTC  CROP  P37 P37_c01.jpg scan_box=0,1606,367,2017 size=625x700 on=page.jpg
2026-12-02 16:04:16 UTC  CROP  P38 P38_c01.jpg scan_box=0,1893,323,2352 size=493x700 on=page.jpg
2026-12-02 16:04:16 UTC  CROP  P40 P40_c01.jpg scan_box=1280,1833,1671,2145 size=700x559 on=page.jpg
2026-12-02 16:23:14 UTC  READINGS  places=13 letters=15 seen_sha256=ee2eb0abcbed2e39aa6999fd68f792a9f9345570a5e87da3e9857b1bef987871
2026-12-02 16:23:38 UTC  CROP  P35 P35_c01.jpg scan_box=1169,188,1642,315 size=700x188 on=G01
2026-12-02 16:23:39 UTC  CROP  P37 P37_c02.jpg scan_box=105,413,350,503 size=700x257 on=G01
2026-12-02 16:23:39 UTC  CROP  X01 X01_c01.jpg scan_box=788,672,894,789 size=634x700 on=G02
2026-12-02 16:23:39 UTC  CROP  X02 X02_c01.jpg scan_box=765,762,871,867 size=700x693 on=G02
2026-12-02 16:23:39 UTC  CROP  X03 X03_c01.jpg scan_box=1592,1034,1679,1137 size=591x700 on=G03
2026-12-02 16:23:39 UTC  CROP  X04 X04_c01.jpg scan_box=673,1247,778,1335 size=700x587 on=G03
2026-12-02 16:23:39 UTC  CROP  X05 X05_c01.jpg scan_box=1242,836,1472,917 size=700x247 on=G02
2026-12-02 16:23:40 UTC  CROP  X06 X06_c01.jpg scan_box=1212,1606,1671,1898 size=700x445 on=page.jpg
2026-12-02 16:23:40 UTC  CROP  X07 X07_c01.jpg scan_box=257,2004,449,2173 size=700x616 on=G05
2026-12-02 16:25:33 UTC  APPLY  places=13 changed=13 page_sha256=565a267aa154c960225cd853db7330cb397cef43cff2089eea7042bcfcac93f0 answers_sha256=09a310b7fc76b4663300bee3ee8fadc94913afed1beb0f4a9b6e8e4f12591b80 unknown_commands=0
2026-12-02 16:25:33 UTC  DONE  all conditions hold
2026-12-02 16:37:31 UTC  DONE  all conditions hold
```
