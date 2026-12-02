# How the run worked: Q89_02_89_011

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q89_02_89_011

Page: cote 89, scan 11. Written by tools/done.py from out/progress.log, 2026-12-02 12:44:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 2 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SKELETON | 6 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 15 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 16 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:29:16 UTC  PLACES  places=21 pictures=4 his=0 placed_by_map=24
2026-12-02 12:30:25 UTC  CROP  P01 P01_c01.jpg scan_box=230,61,574,170 size=700x222
2026-12-02 12:30:25 UTC  CROP  P02 P02_c01.jpg scan_box=744,50,1031,148 size=700x239
2026-12-02 12:30:25 UTC  CROP  P05 P05_c01.jpg scan_box=584,256,928,343 size=700x177
2026-12-02 12:30:26 UTC  CROP  P05 P05_c02.jpg scan_box=990,253,1402,352 size=700x168
2026-12-02 12:30:26 UTC  CROP  P06 P06_c01.jpg scan_box=311,373,427,436 size=700x380
2026-12-02 12:30:26 UTC  CROP  P07 P07_c01.jpg scan_box=597,351,823,432 size=700x251
2026-12-02 12:30:26 UTC  CROP  P08 P08_c01.jpg scan_box=1180,369,1275,428 size=700x435
2026-12-02 12:30:26 UTC  CROP  P09 P09_c01.jpg scan_box=237,483,329,538 size=700x418
2026-12-02 12:30:27 UTC  CROP  P10 P10_c01.jpg scan_box=635,471,727,533 size=700x472
2026-12-02 12:30:27 UTC  CROP  P11 P11_c01.jpg scan_box=1156,434,1306,520 size=700x401
2026-12-02 12:30:27 UTC  CROP  P12 P12_c01.jpg scan_box=231,556,315,626 size=700x583
2026-12-02 12:30:27 UTC  CROP  P13 P13_c01.jpg scan_box=516,543,597,615 size=700x622
2026-12-02 12:30:27 UTC  CROP  P14 P14_c01.jpg scan_box=619,850,931,954 size=700x233
2026-12-02 12:30:28 UTC  CROP  P15 P15_c01.jpg scan_box=238,934,358,1050 size=700x677
2026-12-02 12:30:28 UTC  CROP  P16 P16_c01.jpg scan_box=293,926,742,1049 size=700x192
2026-12-02 12:30:28 UTC  CROP  P17 P17_c01.jpg scan_box=1438,941,1666,1020 size=700x243
2026-12-02 12:30:28 UTC  CROP  P18 P18_c01.jpg scan_box=364,1077,437,1139 size=700x595
2026-12-02 12:30:29 UTC  CROP  P19 P19_c01.jpg scan_box=1219,1038,1636,1181 size=700x240
2026-12-02 12:30:29 UTC  CROP  P20 P20_c01.jpg scan_box=1482,1118,1594,1218 size=700x625
2026-12-02 12:30:29 UTC  CROP  P21 P21_c01.jpg scan_box=311,1312,423,1378 size=700x412
2026-12-02 12:30:29 UTC  CROP  P22 P22_c01.jpg scan_box=1297,1935,1393,1995 size=700x438
2026-12-02 12:30:30 UTC  CROP  P23 P23_c01.jpg scan_box=896,2184,1244,2235 size=700x103
2026-12-02 12:30:30 UTC  CROP  P24 P24_c01.jpg scan_box=743,2280,1059,2341 size=700x135
2026-12-02 12:32:00 UTC  READINGS  places=21 letters=41 seen_sha256=0da1c57a8579d94e939a4af530581284d25778915347fa41e27583719ddfea6a
2026-12-02 12:34:08 UTC  CROP  X01 X01_c01.jpg scan_box=513,2237,656,2300 size=700x308 on=G04
2026-12-02 12:36:20 UTC  APPLY  places=21 changed=5 page_sha256=7a0c2cd75acf79e16b38aacf92dd74ab973642420bdcbedd36cb9afdba44bb55 answers_sha256=ac9005db389b5ec5535b47901b22ee5774ccf1e17035ff6a0aae96e2644eda2e unknown_commands=0
2026-12-02 12:36:20 UTC  DONE  all conditions hold
2026-12-02 12:44:49 UTC  DONE  all conditions hold
```
