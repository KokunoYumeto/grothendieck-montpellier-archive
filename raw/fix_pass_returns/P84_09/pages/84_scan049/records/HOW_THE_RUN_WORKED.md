# How the run worked: P84_09_84_049

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P84_09_84_049

Page: cote 84, scan 49. Written by tools/done.py from out/progress.log, 2026-12-02 08:15:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SKELETON | 8 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 16 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 13 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:05:33 UTC  PLACES  places=21 pictures=5 his=0 placed_by_map=32
2026-12-02 08:07:54 UTC  CROP  P01 P01_c01.jpg scan_box=303,97,767,181 size=700x127
2026-12-02 08:07:54 UTC  CROP  P02 P02_c01.jpg scan_box=327,189,768,277 size=700x140
2026-12-02 08:07:54 UTC  CROP  P02 P02_c02.jpg scan_box=770,170,1116,301 size=700x265
2026-12-02 08:07:54 UTC  CROP  P03 P03_c01.jpg scan_box=185,318,291,406 size=700x581
2026-12-02 08:07:55 UTC  CROP  P03 P03_c02.jpg scan_box=448,312,768,423 size=700x243
2026-12-02 08:07:55 UTC  CROP  P04 P04_c01.jpg scan_box=448,426,807,534 size=700x211
2026-12-02 08:07:55 UTC  CROP  P04 P04_c02.jpg scan_box=845,419,1539,542 size=700x124
2026-12-02 08:07:55 UTC  CROP  P08 P08_c01.jpg scan_box=812,643,971,722 size=700x348
2026-12-02 08:07:55 UTC  CROP  P12 P12_c01.jpg scan_box=573,873,1034,986 size=700x172
2026-12-02 08:07:55 UTC  CROP  P12 P12_c02.jpg scan_box=480,991,1124,1116 size=700x136
2026-12-02 08:07:55 UTC  CROP  P13 P13_c01.jpg scan_box=536,1163,1009,1325 size=700x240
2026-12-02 08:07:56 UTC  CROP  P14 P14_c01.jpg scan_box=171,1333,290,1429 size=700x565
2026-12-02 08:07:56 UTC  CROP  P16 P16_c01.jpg scan_box=350,1462,897,1577 size=700x147
2026-12-02 08:07:56 UTC  CROP  P17 P17_c01.jpg scan_box=404,1566,515,1656 size=700x568
2026-12-02 08:07:56 UTC  CROP  P18 P18_c01.jpg scan_box=503,1560,582,1648 size=628x700
2026-12-02 08:07:56 UTC  CROP  P19 P19_c01.jpg scan_box=608,1561,939,1642 size=700x171
2026-12-02 08:07:56 UTC  CROP  P20 P20_c01.jpg scan_box=776,1650,910,1719 size=700x360
2026-12-02 08:07:56 UTC  CROP  P22 P22_c01.jpg scan_box=1488,1711,1613,1787 size=700x426
2026-12-02 08:07:57 UTC  CROP  P23 P23_c01.jpg scan_box=338,1810,664,1918 size=700x232
2026-12-02 08:07:57 UTC  CROP  P25 P25_c01.jpg scan_box=344,1898,739,2036 size=700x245
2026-12-02 08:07:57 UTC  CROP  P25 P25_c02.jpg scan_box=800,1900,1116,1989 size=700x197
2026-12-02 08:07:57 UTC  CROP  P25 P25_c03.jpg scan_box=1204,1879,1616,1977 size=700x167
2026-12-02 08:07:57 UTC  CROP  P25 P25_c04.jpg scan_box=838,1996,1112,2092 size=700x245
2026-12-02 08:07:57 UTC  CROP  P29 P29_c01.jpg scan_box=876,2267,982,2326 size=700x390
2026-12-02 08:07:57 UTC  CROP  P31 P31_c01.jpg scan_box=1239,2244,1531,2337 size=700x223
2026-12-02 08:07:58 UTC  CROP  P32 P32_c01.jpg scan_box=1528,2278,1643,2353 size=700x457
2026-12-02 08:07:58 UTC  CROP  P33 P33_c01.jpg scan_box=37,198,247,656 size=321x700 on=G01
2026-12-02 08:07:58 UTC  CROP  P33 P33_c02.jpg scan_box=224,18,443,666 size=237x700 on=G01
2026-12-02 08:11:01 UTC  READINGS  places=21 letters=40 seen_sha256=ebb7134ba6cf16e617af7a86b407e7aaf6ad8667314028963dff423c53257319
2026-12-02 08:15:25 UTC  APPLY  places=21 changed=7 page_sha256=77ad420f2b1900308037da56c70a5d8fbffe2855d5b2d1a98ad3e7d4c680c8bc answers_sha256=71fb8b4a66ffd9b15ead1bebc0dfecb5cc40e0afb33a1bad019b398e2c58eff9 unknown_commands=0
2026-12-02 08:15:25 UTC  DONE  all conditions hold
```
