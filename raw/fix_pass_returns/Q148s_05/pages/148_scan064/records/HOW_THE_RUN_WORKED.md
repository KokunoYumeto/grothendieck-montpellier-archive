# How the run worked: Q148s_05_148_064

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q148s_05_148_064

Page: cote 148, scan 64. Written by tools/done.py from out/progress.log, 2026-12-02 15:52:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 2 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 5 |
| low | 6 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:48:18 UTC  PLACES  places=12 pictures=6 his=0 placed_by_map=17
2026-12-02 15:49:07 UTC  CROP  P01 P01_c01.jpg scan_box=1389,266,1534,379 size=700x546
2026-12-02 15:49:07 UTC  CROP  P02 P02_c01.jpg scan_box=1005,372,1185,502 size=700x506
2026-12-02 15:49:07 UTC  CROP  P03 P03_c01.jpg scan_box=1373,398,1536,476 size=700x335
2026-12-02 15:49:07 UTC  CROP  P04 P04_c01.jpg scan_box=1236,463,1366,572 size=700x587
2026-12-02 15:49:07 UTC  CROP  P05 P05_c01.jpg scan_box=1124,837,1294,923 size=700x354
2026-12-02 15:49:07 UTC  CROP  P06 P06_c01.jpg scan_box=1303,1052,1501,1120 size=700x240
2026-12-02 15:49:07 UTC  CROP  P08 P08_c01.jpg scan_box=1206,1121,1518,1222 size=700x227
2026-12-02 15:49:08 UTC  CROP  P11 P11_c01.jpg scan_box=1243,1540,1583,1644 size=700x214
2026-12-02 15:49:08 UTC  CROP  P12 P12_c01.jpg scan_box=1290,1623,1653,1736 size=700x218
2026-12-02 15:49:08 UTC  CROP  P13 P13_c01.jpg scan_box=646,1764,759,1852 size=700x545
2026-12-02 15:49:08 UTC  CROP  P14 P14_c01.jpg scan_box=475,1924,605,2019 size=700x512
2026-12-02 15:49:08 UTC  CROP  P18 P18_c01.jpg scan_box=36,1324,404,1636 size=700x593
2026-12-02 15:49:08 UTC  CROP  P18 P18_c02.jpg scan_box=54,1614,436,1869 size=700x467
2026-12-02 15:49:08 UTC  CROP  X01 X01_c01.jpg scan_box=991,1880,1213,2000 size=700x378 on=G04
2026-12-02 15:50:00 UTC  READINGS  places=12 letters=16 seen_sha256=2d05f33617d0b97ebee7225533ef0f558c0174315687c72192ebc417d23eb7ed
2026-12-02 15:51:08 UTC  CROP  X02 X02_c01.jpg scan_box=707,2010,896,2128 size=700x437 on=G04
2026-12-02 15:51:08 UTC  CROP  X03 X03_c01.jpg scan_box=873,51,1425,183 size=700x167 on=page.jpg
2026-12-02 15:52:02 UTC  APPLY  places=12 changed=6 page_sha256=725ad92033244781f24e4df2ac0b5455fa24c70846de5f20979e0c8a60133eb0 answers_sha256=6603b5a15677de8f18e64e8510b202f158abae4f7930ec1ac10983d0b7330fbe unknown_commands=0
2026-12-02 15:52:02 UTC  DONE  all conditions hold
```
