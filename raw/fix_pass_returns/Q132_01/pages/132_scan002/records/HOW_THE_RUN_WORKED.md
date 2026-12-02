# How the run worked: Q132_01_132_002

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q132_01_132_002

Page: cote 132, scan 2. Written by tools/done.py from out/progress.log, 2026-12-02 12:13:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 1 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 9 |
| low | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:33:51 UTC  PLACES  places=11 pictures=6 his=0 placed_by_map=22
2026-12-02 11:34:43 UTC  CROP  P01 P01_c01.jpg scan_box=209,57,419,211 size=700x513
2026-12-02 11:34:44 UTC  CROP  P06 P06_c01.jpg scan_box=1435,583,1539,633 size=700x337
2026-12-02 11:34:44 UTC  CROP  P07 P07_c01.jpg scan_box=723,732,1024,815 size=700x193
2026-12-02 11:34:44 UTC  CROP  P08 P08_c01.jpg scan_box=1373,757,1567,826 size=700x249
2026-12-02 11:34:44 UTC  CROP  P09 P09_c01.jpg scan_box=1018,882,1234,987 size=700x340
2026-12-02 11:34:44 UTC  CROP  P10 P10_c01.jpg scan_box=1203,931,1416,991 size=700x197
2026-12-02 11:34:44 UTC  CROP  P11 P11_c01.jpg scan_box=929,1015,1119,1084 size=700x254
2026-12-02 11:34:45 UTC  CROP  P16 P16_c01.jpg scan_box=519,1311,775,1444 size=700x364
2026-12-02 11:34:45 UTC  CROP  P17 P17_c01.jpg scan_box=324,1513,536,1643 size=700x429
2026-12-02 11:34:45 UTC  CROP  P17 P17_c02.jpg scan_box=1151,1507,1282,1574 size=700x358
2026-12-02 11:34:45 UTC  CROP  P21 P21_c01.jpg scan_box=1022,2051,1324,2140 size=700x206
2026-12-02 11:34:45 UTC  CROP  P22 P22_c01.jpg scan_box=1067,2212,1198,2303 size=700x486
2026-12-02 11:35:45 UTC  CROP  P17 P17_c03.jpg scan_box=1514,1515,1659,1602 size=700x420
2026-12-02 11:35:45 UTC  CROP  P23 P23_c01.jpg scan_box=16,2169,456,2349 size=700x286 on=page.jpg
2026-12-02 11:36:36 UTC  READINGS  places=11 letters=22 seen_sha256=9852cdf54cb3f49333831c421f79fb5612cc46178b6bd6b1fde000f157cb6ad3
2026-12-02 11:38:51 UTC  APPLY  places=11 changed=3 page_sha256=08187b585195513b15eee85b0a9eaabce286da363a0fd2d778bbbe853d16dec2 answers_sha256=e1faeb03cf7841f6d51dd9c167da85ffc14795cc06a831f64c737b460ff9f611 unknown_commands=0
2026-12-02 11:38:51 UTC  DONE  all conditions hold
2026-12-02 12:13:13 UTC  DONE  all conditions hold
```
