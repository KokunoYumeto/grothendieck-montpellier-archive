# How the run worked: P78_10_78_051

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P78_10_78_051

Page: cote 78, scan 51. Written by tools/done.py from out/progress.log, 2026-12-02 08:18:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 4 |
| SKELETON | 1 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 12 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 12 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-01 18:44:56 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=25
2026-12-02 08:03:56 UTC  CROP  P01 P01_c01.jpg scan_box=176,48,264,132 size=700x668
2026-12-02 08:03:57 UTC  CROP  P02 P02_c01.jpg scan_box=997,79,1114,156 size=700x461
2026-12-02 08:03:57 UTC  CROP  P03 P03_c01.jpg scan_box=1526,91,1638,158 size=700x419
2026-12-02 08:03:57 UTC  CROP  P04 P04_c01.jpg scan_box=312,190,697,273 size=700x151
2026-12-02 08:03:57 UTC  CROP  P04 P04_c02.jpg scan_box=695,196,1075,269 size=700x134
2026-12-02 08:03:57 UTC  CROP  P04 P04_c03.jpg scan_box=1108,195,1666,273 size=700x98
2026-12-02 08:03:57 UTC  CROP  P04 P04_c04.jpg scan_box=423,273,789,348 size=700x143
2026-12-02 08:03:57 UTC  CROP  P04 P04_c05.jpg scan_box=831,278,1441,359 size=700x93
2026-12-02 08:03:58 UTC  CROP  P05 P05_c01.jpg scan_box=1305,368,1589,453 size=700x210
2026-12-02 08:03:58 UTC  CROP  P05 P05_c02.jpg scan_box=1376,427,1650,506 size=700x202
2026-12-02 08:03:58 UTC  CROP  P07 P07_c01.jpg scan_box=444,757,558,842 size=700x522
2026-12-02 08:03:58 UTC  CROP  P08 P08_c01.jpg scan_box=1018,1043,1145,1124 size=700x446
2026-12-02 08:03:58 UTC  CROP  P09 P09_c01.jpg scan_box=1359,1144,1475,1216 size=700x434
2026-12-02 08:03:58 UTC  CROP  P10 P10_c01.jpg scan_box=681,1269,1009,1428 size=700x339
2026-12-02 08:03:58 UTC  CROP  P11 P11_c01.jpg scan_box=1189,1370,1433,1438 size=700x195
2026-12-02 08:03:58 UTC  CROP  P12 P12_c01.jpg scan_box=441,1467,696,1547 size=700x220
2026-12-02 08:03:59 UTC  CROP  P16 P16_c01.jpg scan_box=496,1720,851,1833 size=700x223
2026-12-02 08:03:59 UTC  CROP  P21 P21_c01.jpg scan_box=695,2031,811,2103 size=700x434
2026-12-02 08:03:59 UTC  CROP  P22 P22_c01.jpg scan_box=1407,2020,1582,2095 size=700x300
2026-12-02 08:04:45 UTC  CROP  P23 P23_c01.jpg scan_box=843,2133,949,2207 size=700x489
2026-12-02 08:04:45 UTC  CROP  P24 P24_c01.jpg scan_box=434,2224,546,2304 size=700x500
2026-12-02 08:05:38 UTC  READINGS  places=17 letters=34 seen_sha256=738c56a558eb0a8276ed4f845e521665219bb038dfa89c6b64487d789cc1dd98
2026-12-02 08:07:48 UTC  APPLY  places=17 changed=4 page_sha256=f4064a35959699942f5051f2ba83301bc35ee96a8fcd7938a76cd211a65c0c91 answers_sha256=b8e7c5b17b6deb36b9383ec0a1507b99c4575d88506259777e6f977c3963ae87 unknown_commands=0
2026-12-02 08:07:48 UTC  DONE  all conditions hold
2026-12-02 08:18:32 UTC  DONE  all conditions hold
```
