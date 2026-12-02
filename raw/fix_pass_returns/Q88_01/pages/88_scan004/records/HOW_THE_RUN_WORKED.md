# How the run worked: Q88_01_88_004

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q88_01_88_004

Page: cote 88, scan 4. Written by tools/done.py from out/progress.log, 2026-12-02 12:00:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 1 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 9 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:32:51 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=22
2026-12-02 11:33:56 UTC  CROP  P01 P01_c01.jpg scan_box=755,221,853,300 size=700x564
2026-12-02 11:33:56 UTC  CROP  P02 P02_c01.jpg scan_box=239,407,561,482 size=700x163
2026-12-02 11:33:56 UTC  CROP  P03 P03_c01.jpg scan_box=586,465,760,554 size=700x358
2026-12-02 11:33:57 UTC  CROP  P05 P05_c01.jpg scan_box=525,841,837,971 size=700x292
2026-12-02 11:33:57 UTC  CROP  P05 P05_c02.jpg scan_box=1085,936,1227,1013 size=700x380
2026-12-02 11:33:57 UTC  CROP  P06 P06_c01.jpg scan_box=570,1089,865,1191 size=700x242
2026-12-02 11:33:57 UTC  CROP  P07 P07_c01.jpg scan_box=781,1313,984,1380 size=700x231
2026-12-02 11:33:57 UTC  CROP  P08 P08_c01.jpg scan_box=749,1355,920,1421 size=700x270
2026-12-02 11:33:57 UTC  CROP  P12 P12_c01.jpg scan_box=247,1797,490,1892 size=700x274
2026-12-02 11:33:58 UTC  CROP  P14 P14_c01.jpg scan_box=760,1973,913,2058 size=700x389
2026-12-02 11:33:58 UTC  CROP  P14 P14_c02.jpg scan_box=339,1915,429,1988 size=700x568
2026-12-02 11:33:58 UTC  CROP  P15 P15_c01.jpg scan_box=547,2063,744,2150 size=700x309
2026-12-02 11:33:58 UTC  CROP  P17 P17_c01.jpg scan_box=1006,2065,1390,2145 size=700x146
2026-12-02 11:33:58 UTC  CROP  P18 P18_c01.jpg scan_box=264,2158,547,2237 size=700x195
2026-12-02 11:33:58 UTC  CROP  P19 P19_c01.jpg scan_box=710,2178,948,2224 size=700x135
2026-12-02 11:33:59 UTC  CROP  P20 P20_c01.jpg scan_box=1269,2208,1659,2284 size=700x136
2026-12-02 11:33:59 UTC  CROP  P21 P21_c01.jpg scan_box=827,2286,919,2342 size=700x426
2026-12-02 11:33:59 UTC  CROP  P22 P22_c01.jpg scan_box=1341,2273,1669,2349 size=700x162
2026-12-02 11:34:57 UTC  READINGS  places=16 letters=32 seen_sha256=972d132a14bad50723edefde10b3d78f010f0d01f1eb1e3e82e80e4532e31244
2026-12-02 11:38:01 UTC  APPLY  places=16 changed=7 page_sha256=09827e06244cb5b61be87696d821da8540a2ac9b5496e27639b2562f9524b8e1 answers_sha256=aefd3c2c88d2c41f2993b65bfbb1bd3faed73b4403febc50f9ee1d51e8580bcb unknown_commands=0
2026-12-02 11:38:01 UTC  DONE  all conditions hold
2026-12-02 12:00:52 UTC  DONE  all conditions hold
```
