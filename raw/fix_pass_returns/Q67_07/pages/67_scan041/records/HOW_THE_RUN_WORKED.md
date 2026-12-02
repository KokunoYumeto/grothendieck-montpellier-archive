# How the run worked: Q67_07_67_041

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q67_07_67_041

Page: cote 67, scan 41. Written by tools/done.py from out/progress.log, 2026-12-02 12:52:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:30:31 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=17
2026-12-02 12:31:24 UTC  CROP  P03 P03_c01.jpg scan_box=1143,921,1628,1032 size=700x160
2026-12-02 12:31:25 UTC  CROP  P05 P05_c01.jpg scan_box=829,1223,980,1315 size=700x426
2026-12-02 12:31:25 UTC  CROP  P06 P06_c01.jpg scan_box=1339,1313,1792,1418 size=700x162
2026-12-02 12:31:25 UTC  CROP  P07 P07_c01.jpg scan_box=231,1514,325,1630 size=567x700
2026-12-02 12:31:25 UTC  CROP  P08 P08_c01.jpg scan_box=716,1609,1100,1765 size=700x284
2026-12-02 12:31:25 UTC  CROP  P10 P10_c01.jpg scan_box=717,2062,1041,2213 size=700x326
2026-12-02 12:31:26 UTC  CROP  P11 P11_c01.jpg scan_box=1670,2039,1810,2141 size=700x510
2026-12-02 12:31:26 UTC  CROP  P13 P13_c01.jpg scan_box=1677,2277,1924,2401 size=700x351
2026-12-02 12:31:26 UTC  CROP  P15 P15_c01.jpg scan_box=285,2684,438,2775 size=700x416
2026-12-02 12:31:26 UTC  CROP  P16 P16_c01.jpg scan_box=987,2491,1601,2710 size=700x250
2026-12-02 12:31:26 UTC  CROP  X01 X01_c01.jpg scan_box=1738,801,1998,889 size=700x237 on=G02
2026-12-02 12:32:24 UTC  READINGS  places=10 letters=20 seen_sha256=9df47102be08c1950d798c3fe00fdbf16e7821474ab73161b5a5adf56211b21f
2026-12-02 12:34:06 UTC  CROP  P03 P03_c02.jpg scan_box=1443,933,1625,1027 size=700x362
2026-12-02 12:34:06 UTC  CROP  X02 X02_c01.jpg scan_box=856,2853,1065,2947 size=700x315 on=G05
2026-12-02 12:35:21 UTC  APPLY  places=10 changed=2 page_sha256=2deaed55f310161765a95872892dcf1a1565de0abf9e1894f15c13362c9048f8 answers_sha256=320502c654d9d4b87f4f321c5100b58a3d89716f9cdcce9fe524a1b4306bb281 unknown_commands=0
2026-12-02 12:35:21 UTC  DONE  all conditions hold
2026-12-02 12:44:09 UTC  APPLY  places=10 changed=3 page_sha256=6d0c3a6a9176656d631090b2bf11981b22cf4e83318739300c7c99ef94ad6810 answers_sha256=40c83226625b26ba12c9275b04a5811af0a3ec6344870044fb674c53d784e976 unknown_commands=0
2026-12-02 12:44:09 UTC  DONE  all conditions hold
2026-12-02 12:52:34 UTC  DONE  all conditions hold
```
