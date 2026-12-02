# How the run worked: Q134x2_16_134-2_025

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_16_134-2_025

Page: cote 134-2, scan 25. Written by tools/done.py from out/progress.log, 2026-12-02 12:59:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 6 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:18:49 UTC  PLACES  places=11 pictures=7 his=0 placed_by_map=42
2026-12-02 12:20:26 UTC  CROP  P08 P08_c01.jpg scan_box=843,662,1101,712 size=700x136
2026-12-02 12:20:26 UTC  CROP  P09 P09_c01.jpg scan_box=214,697,283,754 size=700x578
2026-12-02 12:20:26 UTC  CROP  P10 P10_c01.jpg scan_box=1141,707,1207,764 size=700x605
2026-12-02 12:20:26 UTC  CROP  P11 P11_c01.jpg scan_box=368,755,434,814 size=700x626
2026-12-02 12:20:26 UTC  CROP  P14 P14_c01.jpg scan_box=334,1198,391,1251 size=700x651
2026-12-02 12:20:27 UTC  CROP  P15 P15_c01.jpg scan_box=386,1204,446,1254 size=700x583
2026-12-02 12:20:27 UTC  CROP  P18 P18_c01.jpg scan_box=871,1254,1018,1315 size=700x290
2026-12-02 12:20:27 UTC  CROP  P24 P24_c01.jpg scan_box=1429,1507,1586,1587 size=700x357
2026-12-02 12:20:27 UTC  CROP  P28 P28_c01.jpg scan_box=986,1620,1151,1686 size=700x280
2026-12-02 12:20:27 UTC  CROP  P33 P33_c01.jpg scan_box=942,1940,1031,1997 size=700x448
2026-12-02 12:20:28 UTC  CROP  P44 P44_c01.jpg scan_box=20,352,253,884 size=307x700
2026-12-02 12:23:11 UTC  READINGS  places=11 letters=11 seen_sha256=66bbb8fcf95640a26a4db9377b0ac6592c7b7dc69870eaefd543656fe7bac671
2026-12-02 12:24:31 UTC  CROP  P44 P44_c02.jpg scan_box=124,456,180,528 size=544x700 on=page.jpg
2026-12-02 12:24:31 UTC  CROP  X01 X01_c01.jpg scan_box=467,1893,520,1955 size=598x700 on=G07
2026-12-02 12:26:39 UTC  APPLY  places=11 changed=7 page_sha256=d0c4e1c69c2448742404cb53ee078cac16357a82e13fb4ca9d37e87c7c3a8396 answers_sha256=76f86eaea24f189594390948d9c434a23339e2636848216edb5c41129aa07936 unknown_commands=0
2026-12-02 12:26:39 UTC  DONE  all conditions hold
2026-12-02 12:59:11 UTC  DONE  all conditions hold
```
