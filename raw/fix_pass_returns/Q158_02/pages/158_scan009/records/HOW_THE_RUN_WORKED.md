# How the run worked: Q158_02_158_009

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q158_02_158_009

Page: cote 158, scan 9. Written by tools/done.py from out/progress.log, 2026-12-02 12:15:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 9 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:43:24 UTC  PLACES  places=11 pictures=6 his=0 placed_by_map=13
2026-12-02 11:44:53 UTC  CROP  P01 P01_c01.jpg scan_box=127,27,527,126 size=700x173 on=G01
2026-12-02 11:44:53 UTC  CROP  P02 P02_c01.jpg scan_box=129,133,520,193 size=700x107 on=G01
2026-12-02 11:44:54 UTC  CROP  P03 P03_c01.jpg scan_box=214,180,434,240 size=700x191 on=G01
2026-12-02 11:44:54 UTC  CROP  P05 P05_c01.jpg scan_box=523,398,706,519 size=700x463 on=G01
2026-12-02 11:44:54 UTC  CROP  P08 P08_c01.jpg scan_box=517,649,684,775 size=700x528 on=G02
2026-12-02 11:44:54 UTC  CROP  P08 P08_c02.jpg scan_box=667,716,1180,879 size=700x222 on=G02
2026-12-02 11:44:54 UTC  CROP  P09 P09_c01.jpg scan_box=461,1168,797,1386 size=700x454 on=G03
2026-12-02 11:44:54 UTC  CROP  P09 P09_c02.jpg scan_box=520,1403,932,1524 size=700x206 on=G03
2026-12-02 11:44:55 UTC  CROP  P10 P10_c01.jpg scan_box=274,1764,585,1908 size=700x324 on=G04
2026-12-02 11:44:55 UTC  CROP  P11 P11_c01.jpg scan_box=519,1745,588,1829 size=575x700 on=G04
2026-12-02 11:44:55 UTC  CROP  P12 P12_c01.jpg scan_box=666,1912,1262,2068 size=700x183 on=G04
2026-12-02 11:44:55 UTC  CROP  P13 P13_c01.jpg scan_box=668,2116,1158,2265 size=700x213 on=G05
2026-12-02 11:44:55 UTC  CROP  P14 P14_c01.jpg scan_box=0,1697,559,2300 size=649x700 on=page.jpg
2026-12-02 11:44:55 UTC  CROP  P14 P14_c02.jpg scan_box=454,1480,1029,2023 size=700x661 on=page.jpg
2026-12-02 11:46:21 UTC  CROP  P09 P09_c03.jpg scan_box=703,1293,790,1361 size=700x547 on=G03
2026-12-02 11:48:17 UTC  READINGS  places=11 letters=21 seen_sha256=fbfc973f4c813ef1f8fc5166b17f9062cb8d800b795a8cc246e333008d7723fc
2026-12-02 11:49:10 UTC  CROP  P14 P14_c03.jpg scan_box=249,1525,744,1878 size=700x499 on=page.jpg
2026-12-02 11:51:42 UTC  APPLY  places=11 changed=4 page_sha256=390ac7e136b5a5a9fa9d4a25aa169e5aa5fc0d8dd8a130ebd4a8956dad1e31b6 answers_sha256=108e54b4196dd8f1b2393981ada8606b629b0408630d660a7a4a020fbf96644a unknown_commands=0
2026-12-02 11:51:42 UTC  DONE  all conditions hold
2026-12-02 12:15:33 UTC  DONE  all conditions hold
```
