# How the run worked: Q154_07_154_076

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q154_07_154_076

Page: cote 154, scan 76. Written by tools/done.py from out/progress.log, 2026-12-02 08:48:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 7 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 5 |
| SKELETON | 10 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 18 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| changed, without a close-up | 2 |
| kept, on a close-up | 6 |
| kept, without a close-up | 2 |

Changed without a close-up: P16 (none (G02 x0.56)), P27 (none (G03 x0.54)).

## The log

```
2026-12-02 08:18:40 UTC  PLACES  places=26 pictures=4 his=0 placed_by_map=38
2026-12-02 08:22:02 UTC  CROP  P01 P01_c01.jpg scan_box=1187,111,1450,219 size=700x287 on=G01
2026-12-02 08:22:02 UTC  CROP  P02 P02_c01.jpg scan_box=200,206,491,304 size=700x236 on=G01
2026-12-02 08:22:02 UTC  CROP  P03 P03_c01.jpg scan_box=576,205,745,303 size=700x406 on=G01
2026-12-02 08:22:03 UTC  CROP  P04 P04_c01.jpg scan_box=919,393,1207,523 size=700x316 on=G01
2026-12-02 08:22:03 UTC  CROP  P05 P05_c01.jpg scan_box=773,513,1127,626 size=700x223 on=G01
2026-12-02 08:22:03 UTC  CROP  P06 P06_c01.jpg scan_box=798,607,1230,757 size=700x243 on=G01
2026-12-02 08:22:03 UTC  CROP  P07 P07_c01.jpg scan_box=645,733,955,833 size=700x226 on=G01
2026-12-02 08:22:03 UTC  CROP  P08 P08_c01.jpg scan_box=1025,684,1201,792 size=700x430 on=G01
2026-12-02 08:22:03 UTC  CROP  P09 P09_c01.jpg scan_box=155,1031,690,1144 size=700x148 on=G02
2026-12-02 08:22:04 UTC  CROP  P12 P12_c01.jpg scan_box=138,1245,555,1357 size=700x188 on=G03
2026-12-02 08:22:04 UTC  CROP  P13 P13_c01.jpg scan_box=892,1340,1465,1486 size=700x178 on=G03
2026-12-02 08:22:04 UTC  CROP  P18 P18_c01.jpg scan_box=972,1759,1310,1868 size=700x226 on=G04
2026-12-02 08:22:04 UTC  CROP  P21 P21_c01.jpg scan_box=688,1873,1017,1975 size=700x217 on=G04
2026-12-02 08:22:04 UTC  CROP  P25 P25_c01.jpg scan_box=1226,2022,1589,2140 size=700x228 on=G04
2026-12-02 08:22:04 UTC  CROP  P26 P26_c01.jpg scan_box=1769,123,2076,248 size=700x285 on=G01
2026-12-02 08:22:05 UTC  CROP  P28 P28_c01.jpg scan_box=1707,331,1883,436 size=700x418 on=G01
2026-12-02 08:22:05 UTC  CROP  P30 P30_c01.jpg scan_box=1903,535,2195,668 size=700x319 on=G01
2026-12-02 08:22:05 UTC  CROP  P31 P31_c01.jpg scan_box=1713,896,2264,1023 size=700x161 on=G02
2026-12-02 08:22:05 UTC  CROP  P32 P32_c01.jpg scan_box=1711,1021,2115,1180 size=700x275 on=G02
2026-12-02 08:22:05 UTC  CROP  P33 P33_c01.jpg scan_box=2701,1095,2939,1240 size=700x426 on=G03
2026-12-02 08:22:05 UTC  CROP  P34 P34_c01.jpg scan_box=1685,1331,2408,1500 size=700x164 on=G03
2026-12-02 08:22:05 UTC  CROP  P36 P36_c01.jpg scan_box=2632,1348,2748,1438 size=700x543 on=G03
2026-12-02 08:22:06 UTC  CROP  P37 P37_c01.jpg scan_box=2292,1499,2472,1604 size=700x408 on=G04
2026-12-02 08:22:06 UTC  CROP  P38 P38_c01.jpg scan_box=2492,1964,2990,2211 size=700x347 on=G04
2026-12-02 08:22:06 UTC  CROP  P38 P38_c02.jpg scan_box=2141,1949,2553,2148 size=700x338 on=G04
2026-12-02 08:27:18 UTC  CROP  P04 P04_c02.jpg scan_box=1055,394,1253,512 size=700x417 on=G01
2026-12-02 08:27:18 UTC  CROP  P10 P10_c01.jpg scan_box=401,1162,529,1237 size=700x410 on=G02
2026-12-02 08:30:00 UTC  READINGS  places=26 letters=51 seen_sha256=48abc87c49047fe29d69029b7a40df444fc897ff3a2a6275b7fe733d07a98ae4
2026-12-02 08:38:04 UTC  CROP  P13 P13_c02.jpg scan_box=909,1355,1080,1455 size=700x409 on=G03
2026-12-02 08:38:04 UTC  CROP  X01 X01_c01.jpg scan_box=2619,765,2875,871 size=700x290 on=G02
2026-12-02 08:46:03 UTC  APPLY  places=26 changed=19 page_sha256=6ba57d4d051d887ffb631258cafb4a814ba6b6b4c97dc3cd7cacda2bd7246c2f answers_sha256=c529e302eb7fed174ad66922f367442a96a978d32c8468b5c08d8da266e0375d unknown_commands=0
2026-12-02 08:46:03 UTC  DONE  all conditions hold
2026-12-02 08:48:03 UTC  DONE  all conditions hold
```
