# How the run worked: Q156x5s_02_156-5_014

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x5s_02_156-5_014

Page: cote 156-5, scan 14. Written by tools/done.py from out/progress.log, 2026-12-02 16:29:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 3 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SENSE | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 16:02:04 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=13
2026-12-02 16:03:34 UTC  CROP  P01 P01_c01.jpg scan_box=878,217,1160,299 size=700x204
2026-12-02 16:03:34 UTC  CROP  P01 P01_c02.jpg scan_box=619,273,1057,383 size=700x176 on=G02
2026-12-02 16:03:35 UTC  CROP  P03 P03_c01.jpg scan_box=1017,378,1463,476 size=700x154
2026-12-02 16:03:35 UTC  CROP  P04 P04_c01.jpg scan_box=876,570,1079,685 size=700x397
2026-12-02 16:03:35 UTC  CROP  P05 P05_c01.jpg scan_box=687,672,895,772 size=700x337
2026-12-02 16:03:35 UTC  CROP  P06 P06_c01.jpg scan_box=935,639,1553,782 size=700x162
2026-12-02 16:03:35 UTC  CROP  P07 P07_c01.jpg scan_box=399,1274,576,1390 size=700x459
2026-12-02 16:03:36 UTC  CROP  P08 P08_c01.jpg scan_box=310,1460,400,1570 size=573x700
2026-12-02 16:03:36 UTC  CROP  P09 P09_c01.jpg scan_box=598,1535,716,1629 size=700x558
2026-12-02 16:03:36 UTC  CROP  P10 P10_c01.jpg scan_box=921,1598,1207,1708 size=700x269
2026-12-02 16:03:36 UTC  CROP  P11 P11_c01.jpg scan_box=761,1691,999,1807 size=700x341
2026-12-02 16:03:36 UTC  CROP  P12 P12_c01.jpg scan_box=900,1806,983,1876 size=700x590
2026-12-02 16:03:36 UTC  CROP  P13 P13_c01.jpg scan_box=315,1980,683,2072 size=700x175
2026-12-02 16:03:37 UTC  CROP  P13 P13_c02.jpg scan_box=1175,2066,1648,2202 size=700x201
2026-12-02 16:05:17 UTC  READINGS  places=12 letters=19 seen_sha256=22973d39274845f7a8edf489e637d96e7c33e62d6b14fa07947760281c89ec32
2026-12-02 16:24:57 UTC  CROP  X01 X01_c01.jpg scan_box=299,127,415,203 size=700x459 on=page.jpg
2026-12-02 16:24:57 UTC  CROP  X02 X02_c01.jpg scan_box=719,1541,808,1611 size=700x551 on=G03
2026-12-02 16:24:57 UTC  CROP  X03 X03_c01.jpg scan_box=1488,2053,1653,2176 size=700x522 on=G04
2026-12-02 16:29:02 UTC  APPLY  places=12 changed=10 page_sha256=f7251335c11e7471dbbe840076a272f9ba95bd1348c452963c775b1b04cf2244 answers_sha256=dfd7e7d930b5307800d6c28b828b7729f1715418d26e72762146615f502baa91 unknown_commands=0
2026-12-02 16:29:02 UTC  DONE  all conditions hold
2026-12-02 16:29:57 UTC  DONE  all conditions hold
```
