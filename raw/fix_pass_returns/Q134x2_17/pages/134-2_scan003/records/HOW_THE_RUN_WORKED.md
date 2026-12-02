# How the run worked: Q134x2_17_134-2_003

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_17_134-2_003

Page: cote 134-2, scan 3. Written by tools/done.py from out/progress.log, 2026-12-02 09:09:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 5 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 14 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:26:40 UTC  PLACES  places=15 pictures=3 his=0 placed_by_map=13
2026-12-02 08:27:56 UTC  CROP  P01 P01_c01.jpg scan_box=549,286,733,337 size=700x194
2026-12-02 08:27:57 UTC  CROP  P02 P02_c01.jpg scan_box=803,284,965,340 size=700x242
2026-12-02 08:27:57 UTC  CROP  P03 P03_c01.jpg scan_box=625,470,978,515 size=700x89
2026-12-02 08:27:57 UTC  CROP  P04 P04_c01.jpg scan_box=709,535,1311,581 size=700x53
2026-12-02 08:27:57 UTC  CROP  P05 P05_c01.jpg scan_box=759,613,1249,652 size=700x56
2026-12-02 08:27:57 UTC  CROP  P06 P06_c01.jpg scan_box=705,643,1194,689 size=700x66
2026-12-02 08:27:57 UTC  CROP  P07 P07_c01.jpg scan_box=218,691,745,760 size=700x92
2026-12-02 08:27:57 UTC  CROP  P08 P08_c01.jpg scan_box=223,750,399,810 size=700x239
2026-12-02 08:27:58 UTC  CROP  P09 P09_c01.jpg scan_box=954,748,1049,796 size=700x354
2026-12-02 08:27:58 UTC  CROP  P10 P10_c01.jpg scan_box=172,811,504,864 size=700x112
2026-12-02 08:27:58 UTC  CROP  P11 P11_c01.jpg scan_box=168,883,359,954 size=700x260
2026-12-02 08:27:58 UTC  CROP  P12 P12_c01.jpg scan_box=945,1037,1184,1114 size=700x226
2026-12-02 08:27:58 UTC  CROP  P13 P13_c01.jpg scan_box=810,1118,976,1277 size=700x670
2026-12-02 08:27:58 UTC  CROP  P14 P14_c01.jpg scan_box=800,1224,941,1461 size=416x700 on=page.jpg
2026-12-02 08:27:59 UTC  CROP  P15 P15_c01.jpg scan_box=84,124,212,784 size=136x700 on=page.jpg
2026-12-02 08:28:48 UTC  READINGS  places=15 letters=30 seen_sha256=0e12b191c0bfe27baba93661709b1c7f75fe36d74f3b05bae54184cb6cab6388
2026-12-02 08:30:20 UTC  CROP  X01 X01_c01.jpg scan_box=1009,1095,1197,1204 size=700x406 on=G03
2026-12-02 08:31:38 UTC  APPLY  places=15 changed=7 page_sha256=b4ad5d5c75a0d6a061816d54a48b4e4b7af9d3c65775bbc53ad53feccde134db answers_sha256=14e5768829223a430ec0f6d9d744f16dbe616acffdab902b648391c4fc66054d unknown_commands=0
2026-12-02 08:31:38 UTC  DONE  all conditions hold
2026-12-02 09:09:34 UTC  DONE  all conditions hold
```
