# How the run worked: P78_12_78_062

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P78_12_78_062

Page: cote 78, scan 62. Written by tools/done.py from out/progress.log, 2026-12-02 08:29:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 6 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 11 |
| medium | 3 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 6 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:06:36 UTC  PLACES  places=14 pictures=3 his=0 placed_by_map=19
2026-12-02 08:08:16 UTC  CROP  P01 P01_c01.jpg scan_box=947,57,1171,155 size=700x306
2026-12-02 08:08:16 UTC  CROP  P01 P01_c02.jpg scan_box=1175,59,1324,153 size=700x442
2026-12-02 08:08:16 UTC  CROP  P03 P03_c01.jpg scan_box=1198,187,1343,281 size=700x454
2026-12-02 08:08:16 UTC  CROP  P09 P09_c01.jpg scan_box=791,642,956,723 size=700x344
2026-12-02 08:08:17 UTC  CROP  P09 P09_c02.jpg scan_box=1124,625,1318,722 size=700x350
2026-12-02 08:08:17 UTC  CROP  P10 P10_c01.jpg scan_box=856,763,1145,926 size=700x395
2026-12-02 08:08:17 UTC  CROP  P10 P10_c02.jpg scan_box=1103,828,1347,932 size=700x298
2026-12-02 08:08:17 UTC  CROP  P10 P10_c03.jpg scan_box=1334,820,1491,918 size=700x437
2026-12-02 08:08:17 UTC  CROP  P11 P11_c01.jpg scan_box=446,1007,861,1101 size=700x159
2026-12-02 08:08:17 UTC  CROP  P12 P12_c01.jpg scan_box=795,913,1177,996 size=700x152
2026-12-02 08:08:17 UTC  CROP  P16 P16_c01.jpg scan_box=966,1276,1113,1373 size=700x462
2026-12-02 08:08:18 UTC  CROP  P17 P17_c01.jpg scan_box=1041,1406,1362,1543 size=700x299
2026-12-02 08:08:18 UTC  CROP  P18 P18_c01.jpg scan_box=291,1658,453,1769 size=700x480
2026-12-02 08:08:18 UTC  CROP  P19 P19_c01.jpg scan_box=882,1555,1193,1655 size=700x225
2026-12-02 08:08:18 UTC  CROP  P19 P19_c02.jpg scan_box=1194,1536,1366,1622 size=700x350
2026-12-02 08:08:18 UTC  CROP  P20 P20_c01.jpg scan_box=37,697,305,812 size=700x300 on=G02
2026-12-02 08:08:18 UTC  CROP  P21 P21_c01.jpg scan_box=133,801,220,885 size=700x676 on=G02
2026-12-02 08:08:19 UTC  CROP  P22 P22_c01.jpg scan_box=45,862,159,944 size=700x504 on=G02
2026-12-02 08:09:33 UTC  READINGS  places=14 letters=26 seen_sha256=b0d21fc3e7c64e124114f18770f362dcdc682392baf538c395f7572221d7bbad
2026-12-02 08:11:18 UTC  CROP  X02 X02_c01.jpg scan_box=565,1841,913,1993 size=700x306 on=page.jpg
2026-12-02 08:12:27 UTC  APPLY  places=14 changed=8 page_sha256=5fd1cb318dddc98407c7ddc4a70e467536d9ed2bf1ee5a29fc6eb731efeaebad answers_sha256=70299830e0daf2c72820e91cb787752136858da72400728d469ab6ab07bb125a unknown_commands=0
2026-12-02 08:12:27 UTC  DONE  all conditions hold
2026-12-02 08:29:40 UTC  DONE  all conditions hold
```
