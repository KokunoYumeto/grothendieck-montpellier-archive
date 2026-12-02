# How the run worked: Q111_02_111_011

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q111_02_111_011

Page: cote 111, scan 11. Written by tools/done.py from out/progress.log, 2026-12-02 09:28:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 2 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 8 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| changed, without a close-up | 1 |
| kept, on a close-up | 7 |

Changed without a close-up: P05 (none (G01 x1.00)).

## The log

```
2026-12-02 09:10:50 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=13
2026-12-02 09:12:01 UTC  CROP  P01 P01_c01.jpg scan_box=1540,186,1691,242 size=700x260
2026-12-02 09:12:01 UTC  CROP  P02 P02_c01.jpg scan_box=719,270,958,328 size=700x170
2026-12-02 09:12:01 UTC  CROP  P04 P04_c01.jpg scan_box=366,412,602,469 size=700x169
2026-12-02 09:12:01 UTC  CROP  P06 P06_c01.jpg scan_box=246,485,471,543 size=700x180
2026-12-02 09:12:01 UTC  CROP  P07 P07_c01.jpg scan_box=1509,552,1689,610 size=700x226
2026-12-02 09:12:02 UTC  CROP  P08 P08_c01.jpg scan_box=1445,764,1689,828 size=700x184
2026-12-02 09:12:02 UTC  CROP  P09 P09_c01.jpg scan_box=953,909,1011,985 size=534x700
2026-12-02 09:12:02 UTC  CROP  P13 P13_c01.jpg scan_box=210,1042,854,1251 size=700x227
2026-12-02 09:12:02 UTC  CROP  P13 P13_c02.jpg scan_box=819,1042,1360,1241 size=700x257
2026-12-02 09:12:02 UTC  CROP  P13 P13_c03.jpg scan_box=1322,1041,1632,1243 size=700x456
2026-12-02 09:12:02 UTC  CROP  P14 P14_c01.jpg scan_box=45,261,181,495 size=407x700 on=G01
2026-12-02 09:12:03 UTC  CROP  P16 P16_c01.jpg scan_box=117,1088,216,1410 size=215x700 on=G04
2026-12-02 09:12:03 UTC  CROP  P17 P17_c01.jpg scan_box=206,1233,877,1460 size=700x237 on=G04
2026-12-02 09:13:09 UTC  READINGS  places=12 letters=19 seen_sha256=a3664098a55626d4846229360768612fc9763e2ffca232fbda45cf5304424b9c
2026-12-02 09:14:40 UTC  CROP  P13 P13_c04.jpg scan_box=1013,1221,1624,1384 size=700x187
2026-12-02 09:16:03 UTC  APPLY  places=12 changed=5 page_sha256=f1d6585edba528b10a1e8fe72f51e549256c3b7067aba0412f09cf4b7f71f040 answers_sha256=fcbe39200dd4148fb3b4f74d7eabc105b78ba367bb43ff28c213a4d8cb3d88e3 unknown_commands=0
2026-12-02 09:16:03 UTC  DONE  all conditions hold
2026-12-02 09:19:54 UTC  APPLY  places=12 changed=5 page_sha256=f1d6585edba528b10a1e8fe72f51e549256c3b7067aba0412f09cf4b7f71f040 answers_sha256=00b3661ab1a446d977efd45e46a814463f91d623ef85144a1b5da6e7b7bfbc04 unknown_commands=0
2026-12-02 09:19:54 UTC  DONE  all conditions hold
2026-12-02 09:28:58 UTC  DONE  all conditions hold
```
