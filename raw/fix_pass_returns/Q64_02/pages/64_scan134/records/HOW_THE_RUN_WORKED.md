# How the run worked: Q64_02_64_134

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_02_64_134

Page: cote 64, scan 134. Written by tools/done.py from out/progress.log, 2026-12-02 12:04:20 UTC.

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
| a letter | 2 |
| mine | 3 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:49:27 UTC  PLACES  places=11 pictures=7 his=0 placed_by_map=20
2026-12-02 11:50:36 UTC  CROP  P01 P01_c01.jpg scan_box=560,68,861,199 size=700x305
2026-12-02 11:50:37 UTC  CROP  P06 P06_c01.jpg scan_box=659,692,744,776 size=700x692
2026-12-02 11:50:37 UTC  CROP  P07 P07_c01.jpg scan_box=910,660,1147,750 size=700x266
2026-12-02 11:50:37 UTC  CROP  P09 P09_c01.jpg scan_box=376,1008,550,1088 size=700x322
2026-12-02 11:50:37 UTC  CROP  P10 P10_c01.jpg scan_box=1402,998,1622,1069 size=700x226
2026-12-02 11:50:37 UTC  CROP  P11 P11_c01.jpg scan_box=895,1079,1166,1213 size=700x346
2026-12-02 11:50:37 UTC  CROP  P12 P12_c01.jpg scan_box=689,1227,805,1300 size=700x441
2026-12-02 11:50:38 UTC  CROP  P14 P14_c01.jpg scan_box=285,1558,683,1676 size=700x208
2026-12-02 11:50:38 UTC  CROP  P15 P15_c01.jpg scan_box=542,1672,828,1770 size=700x240
2026-12-02 11:50:38 UTC  CROP  P20 P20_c01.jpg scan_box=304,2239,552,2322 size=700x234
2026-12-02 11:50:38 UTC  CROP  P21 P21_c01.jpg scan_box=11,359,408,642 size=700x499 on=page.jpg
2026-12-02 11:50:38 UTC  CROP  P21 P21_c02.jpg scan_box=15,562,392,902 size=700x631 on=page.jpg
2026-12-02 11:50:38 UTC  CROP  X01 X01_c01.jpg scan_box=274,1435,797,1562 size=700x170 on=G04
2026-12-02 11:52:37 UTC  READINGS  places=11 letters=20 seen_sha256=aa4c37104450f1af4b38830a3b08cae206dca668bc1aa6546b890413aaacd9cb
2026-12-02 11:54:53 UTC  CROP  P21 P21_c03.jpg scan_box=207,562,352,670 size=700x521 on=page.jpg
2026-12-02 11:55:10 UTC  CROP  P21 P21_c04.jpg scan_box=275,522,380,598 size=700x507 on=page.jpg
2026-12-02 11:56:29 UTC  APPLY  places=11 changed=7 page_sha256=ab8cf38f1772f6e3c95795e130826ac8d027aa8432054f7fddf5a2cb25e0c0ef answers_sha256=f9a7607edc82938c75fa3f3868c6468bd7e99c0293221c9fa5624483fd42f69d unknown_commands=0
2026-12-02 11:56:29 UTC  DONE  all conditions hold
2026-12-02 12:04:20 UTC  DONE  all conditions hold
```
