# How the run worked: Q94_01_94_003

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q94_01_94_003

Page: cote 94, scan 3. Written by tools/done.py from out/progress.log, 2026-12-02 12:06:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 3 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| PLAIN | 1 |
| SKELETON | 1 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 13 |
| low | 6 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 15 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:22:11 UTC  PLACES  places=20 pictures=5 his=0 placed_by_map=23
2026-12-02 11:23:13 UTC  CROP  P01 P01_c01.jpg scan_box=149,48,502,153 size=700x208
2026-12-02 11:23:13 UTC  CROP  P02 P02_c01.jpg scan_box=479,169,622,242 size=700x357
2026-12-02 11:23:13 UTC  CROP  P03 P03_c01.jpg scan_box=271,252,680,330 size=700x133
2026-12-02 11:23:13 UTC  CROP  P04 P04_c01.jpg scan_box=189,472,290,565 size=700x645
2026-12-02 11:23:14 UTC  CROP  P04 P04_c02.jpg scan_box=339,530,751,638 size=700x183
2026-12-02 11:23:14 UTC  CROP  P05 P05_c01.jpg scan_box=1235,532,1317,617 size=675x700
2026-12-02 11:23:14 UTC  CROP  P07 P07_c01.jpg scan_box=1545,536,1628,628 size=632x700
2026-12-02 11:23:14 UTC  CROP  P08 P08_c01.jpg scan_box=779,655,862,742 size=668x700
2026-12-02 11:23:14 UTC  CROP  P09 P09_c01.jpg scan_box=860,652,1147,726 size=700x180
2026-12-02 11:23:14 UTC  CROP  P11 P11_c01.jpg scan_box=535,783,914,893 size=700x203
2026-12-02 11:23:14 UTC  CROP  P12 P12_c01.jpg scan_box=285,986,359,1058 size=700x681
2026-12-02 11:23:15 UTC  CROP  P12 P12_c02.jpg scan_box=1210,1051,1566,1139 size=700x173
2026-12-02 11:23:15 UTC  CROP  P13 P13_c01.jpg scan_box=207,1286,523,1412 size=700x279
2026-12-02 11:23:15 UTC  CROP  P14 P14_c01.jpg scan_box=404,1416,532,1477 size=700x334
2026-12-02 11:23:15 UTC  CROP  P16 P16_c01.jpg scan_box=396,1533,605,1603 size=700x234
2026-12-02 11:23:16 UTC  CROP  P16 P16_c02.jpg scan_box=772,1521,972,1588 size=700x234
2026-12-02 11:23:16 UTC  CROP  P17 P17_c01.jpg scan_box=1360,1467,1449,1558 size=685x700
2026-12-02 11:23:16 UTC  CROP  P18 P18_c01.jpg scan_box=1044,1543,1392,1605 size=700x125
2026-12-02 11:23:16 UTC  CROP  P19 P19_c01.jpg scan_box=1387,1536,1656,1615 size=700x206
2026-12-02 11:23:16 UTC  CROP  P20 P20_c01.jpg scan_box=392,1712,477,1800 size=676x700
2026-12-02 11:23:16 UTC  CROP  P21 P21_c01.jpg scan_box=623,1699,802,1785 size=700x336
2026-12-02 11:23:17 UTC  CROP  P22 P22_c01.jpg scan_box=555,1776,718,1865 size=700x382
2026-12-02 11:23:17 UTC  CROP  P23 P23_c01.jpg scan_box=279,2008,355,2074 size=700x608
2026-12-02 11:24:31 UTC  READINGS  places=20 letters=39 seen_sha256=5d7b65209ff042fd9c20f616fa5c8d0c394bc2788da014b92a0331b30a010ee0
2026-12-02 11:25:37 UTC  CROP  P01 P01_c02.jpg scan_box=489,53,729,145 size=700x268
2026-12-02 11:28:26 UTC  APPLY  places=20 changed=5 page_sha256=1909a6db50c180ead5bc725061b45c0852830dfee2b0e46633dc0fb2e7fac62f answers_sha256=95f53e6b224778a2683d6c45ff0696347dcd180f61212392d33ba4c58fb6de50 unknown_commands=0
2026-12-02 11:28:27 UTC  DONE  all conditions hold
2026-12-02 12:06:58 UTC  DONE  all conditions hold
```
