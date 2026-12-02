# How the run worked: Q16s_01_16_005

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q16s_01_16_005

Page: cote 16, scan 5. Written by tools/done.py from out/progress.log, 2026-12-02 15:52:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 2 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 3 |
| low | 2 |
| medium | 7 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 6 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:46:55 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=28
2026-12-02 15:48:11 UTC  CROP  P01 P01_c01.jpg scan_box=200,56,852,149 size=700x100
2026-12-02 15:48:11 UTC  CROP  P04 P04_c01.jpg scan_box=1150,148,1347,226 size=700x277
2026-12-02 15:48:12 UTC  CROP  P05 P05_c01.jpg scan_box=1028,217,1659,292 size=700x83
2026-12-02 15:48:12 UTC  CROP  P10 P10_c01.jpg scan_box=538,692,717,770 size=700x305
2026-12-02 15:48:12 UTC  CROP  P18 P18_c01.jpg scan_box=897,993,1669,1104 size=700x101 on=G03
2026-12-02 15:48:12 UTC  CROP  P19 P19_c01.jpg scan_box=973,1068,1270,1121 size=700x125
2026-12-02 15:48:12 UTC  CROP  P20 P20_c01.jpg scan_box=184,1179,644,1296 size=700x178
2026-12-02 15:48:12 UTC  CROP  P20 P20_c02.jpg scan_box=956,1120,1515,1240 size=700x150
2026-12-02 15:48:13 UTC  CROP  P21 P21_c01.jpg scan_box=284,1368,587,1482 size=700x263
2026-12-02 15:48:13 UTC  CROP  P21 P21_c02.jpg scan_box=741,1346,1356,1467 size=700x138
2026-12-02 15:48:13 UTC  CROP  P23 P23_c01.jpg scan_box=388,1789,713,1877 size=700x190
2026-12-02 15:48:13 UTC  CROP  P25 P25_c01.jpg scan_box=1106,1912,1322,1995 size=700x269
2026-12-02 15:48:13 UTC  CROP  P26 P26_c01.jpg scan_box=1362,1943,1585,2005 size=700x195
2026-12-02 15:48:13 UTC  CROP  P27 P27_c01.jpg scan_box=1352,2024,1451,2085 size=700x431
2026-12-02 15:48:56 UTC  CROP  P19 P19_c02.jpg scan_box=1117,1058,1373,1120 size=700x170
2026-12-02 15:49:37 UTC  READINGS  places=12 letters=13 seen_sha256=482d327a79227c48f2335a3abae55fd22d2b2dd11aa37293de26782428cecc22
2026-12-02 15:52:08 UTC  APPLY  places=12 changed=5 page_sha256=36a555ff6d9c331017c80b5391e0cb63269af5620f39e559e4f2c2dacd3395e8 answers_sha256=d07ed1be76c4dd00e5676ea6444d75fe174afbc3e77569d6783fab38bd4e9cc5 unknown_commands=0
2026-12-02 15:52:08 UTC  DONE  all conditions hold
```
