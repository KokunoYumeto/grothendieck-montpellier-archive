# How the run worked: Q133_06_133_039

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q133_06_133_039

Page: cote 133, scan 39. Written by tools/done.py from out/progress.log, 2026-12-02 13:11:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:19:55 UTC  PLACES  places=11 pictures=2 his=0 placed_by_map=10
2026-12-02 12:22:12 UTC  CROP  P01 P01_c01.jpg scan_box=4,74,414,340 size=700x454
2026-12-02 12:22:12 UTC  CROP  P01 P01_c02.jpg scan_box=287,129,655,271 size=700x270
2026-12-02 12:22:13 UTC  CROP  P02 P02_c01.jpg scan_box=397,293,1088,418 size=700x127
2026-12-02 12:22:13 UTC  CROP  P03 P03_c01.jpg scan_box=207,424,651,660 size=700x372
2026-12-02 12:22:13 UTC  CROP  P04 P04_c01.jpg scan_box=105,785,388,904 size=700x294
2026-12-02 12:22:13 UTC  CROP  P04 P04_c02.jpg scan_box=392,730,844,884 size=700x238
2026-12-02 12:22:13 UTC  CROP  P05 P05_c01.jpg scan_box=346,962,564,1096 size=700x430
2026-12-02 12:22:14 UTC  CROP  P06 P06_c01.jpg scan_box=439,996,882,1085 size=700x141
2026-12-02 12:22:14 UTC  CROP  P08 P08_c01.jpg scan_box=721,1084,986,1160 size=700x201
2026-12-02 12:22:14 UTC  CROP  P09 P09_c01.jpg scan_box=359,1131,581,1245 size=700x359
2026-12-02 12:22:14 UTC  CROP  P10 P10_c01.jpg scan_box=780,1188,1131,1272 size=700x168
2026-12-02 12:22:14 UTC  CROP  P11 P11_c01.jpg scan_box=1106,37,1195,93 size=700x440
2026-12-02 12:22:15 UTC  CROP  P12 P12_c01.jpg scan_box=875,1003,1188,1056 size=700x119 on=G02
2026-12-02 12:23:34 UTC  READINGS  places=11 letters=21 seen_sha256=124100ab0db7a39bf3acfe83c56d99ecd350c8dc47d172080acf877d656d9029
2026-12-02 12:25:41 UTC  CROP  P11 P11_c02.jpg scan_box=270,0,749,67 size=700x98 on=G01
2026-12-02 12:25:41 UTC  CROP  X01 X01_c01.jpg scan_box=282,138,512,255 size=700x356 on=G01
2026-12-02 12:27:53 UTC  APPLY  places=11 changed=9 page_sha256=8f70518e434eb25e3b777480109137911e2d87b1ed44d7894a174f4783e8d8a4 answers_sha256=fbd057d0cff6cec56233d2aac1ab5593576de983db75b87a3f2806114c674e61 unknown_commands=0
2026-12-02 12:27:53 UTC  DONE  all conditions hold
2026-12-02 12:57:31 UTC  APPLY  places=11 changed=9 page_sha256=0e8d8db8bd319f1ae401c3263287d8be7b2d24586e1fc81811342c8076d09d26 answers_sha256=ff513fdfe1ddce3ccaa4d48d484bdb3bb244a9227fa6d524f9160b824ff60afa unknown_commands=0
2026-12-02 12:57:31 UTC  DONE  all conditions hold
2026-12-02 13:11:08 UTC  DONE  all conditions hold
```
