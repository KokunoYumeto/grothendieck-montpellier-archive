# How the run worked: Q98_07_98_043

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q98_07_98_043

Page: cote 98, scan 43. Written by tools/done.py from out/progress.log, 2026-12-02 12:36:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 3 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 5 |
| low | 4 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:58:37 UTC  PLACES  places=13 pictures=3 his=0 placed_by_map=15
2026-12-02 12:01:06 UTC  CROP  P01 P01_c01.jpg scan_box=834,117,926,181 size=700x487
2026-12-02 12:01:06 UTC  CROP  P02 P02_c01.jpg scan_box=386,200,495,305 size=700x674
2026-12-02 12:01:06 UTC  CROP  P02 P02_c02.jpg scan_box=1126,215,1399,322 size=700x274
2026-12-02 12:01:07 UTC  CROP  P03 P03_c01.jpg scan_box=795,320,1003,409 size=700x300
2026-12-02 12:01:07 UTC  CROP  P04 P04_c01.jpg scan_box=919,379,1652,467 size=700x84 on=page.jpg
2026-12-02 12:01:07 UTC  CROP  P05 P05_c01.jpg scan_box=560,453,695,542 size=700x461
2026-12-02 12:01:07 UTC  CROP  P05 P05_c02.jpg scan_box=853,450,1098,535 size=700x243
2026-12-02 12:01:07 UTC  CROP  P06 P06_c01.jpg scan_box=1190,465,1487,612 size=700x346
2026-12-02 12:01:07 UTC  CROP  P08 P08_c01.jpg scan_box=1012,655,1154,729 size=700x365
2026-12-02 12:01:08 UTC  CROP  P10 P10_c01.jpg scan_box=1046,759,1244,810 size=700x180
2026-12-02 12:01:08 UTC  CROP  P11 P11_c01.jpg scan_box=516,852,629,927 size=700x465
2026-12-02 12:01:08 UTC  CROP  P11 P11_c02.jpg scan_box=619,850,801,921 size=700x273
2026-12-02 12:01:08 UTC  CROP  P12 P12_c01.jpg scan_box=674,1065,960,1133 size=700x166
2026-12-02 12:01:08 UTC  CROP  P12 P12_c02.jpg scan_box=980,1073,1170,1137 size=700x236
2026-12-02 12:01:09 UTC  CROP  P13 P13_c01.jpg scan_box=976,1134,1097,1218 size=700x486
2026-12-02 12:01:09 UTC  CROP  P14 P14_c01.jpg scan_box=1325,1152,1510,1241 size=700x337
2026-12-02 12:01:09 UTC  CROP  P15 P15_c01.jpg scan_box=858,1383,1101,1474 size=700x262
2026-12-02 12:01:09 UTC  CROP  P15 P15_c02.jpg scan_box=1213,1375,1341,1496 size=700x662
2026-12-02 12:04:28 UTC  READINGS  places=13 letters=25 seen_sha256=0f85125da8a1d81b4255d2ed1d6e12d573fc48a675a7f407eedf2044124948c0
2026-12-02 12:12:10 UTC  APPLY  places=13 changed=7 page_sha256=dccc320e8920b05608f515a9b75965e50fcc71a6f28856bfda3bbcdc8e51c6bd answers_sha256=002fe14e26dbb3c824a1117a2f5df81eb4bc6c0ed202b97f98553431e4b9e9fe unknown_commands=0
2026-12-02 12:12:10 UTC  DONE  all conditions hold
2026-12-02 12:36:10 UTC  DONE  all conditions hold
```
