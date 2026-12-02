# How the run worked: Q130_02_130_012

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q130_02_130_012

Page: cote 130, scan 12. Written by tools/done.py from out/progress.log, 2026-12-02 13:14:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:53:11 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=19
2026-12-02 12:54:20 UTC  CROP  P01 P01_c01.jpg scan_box=258,65,365,135 size=700x458
2026-12-02 12:54:20 UTC  CROP  P02 P02_c01.jpg scan_box=489,57,641,161 size=700x479
2026-12-02 12:54:21 UTC  CROP  P02 P02_c02.jpg scan_box=686,65,842,184 size=700x534
2026-12-02 12:54:21 UTC  CROP  P05 P05_c01.jpg scan_box=887,149,1058,246 size=700x397
2026-12-02 12:54:21 UTC  CROP  P07 P07_c01.jpg scan_box=1118,382,1268,467 size=700x397
2026-12-02 12:54:22 UTC  CROP  P09 P09_c01.jpg scan_box=267,748,490,877 size=700x405
2026-12-02 12:54:22 UTC  CROP  P10 P10_c01.jpg scan_box=518,760,984,866 size=700x159
2026-12-02 12:54:22 UTC  CROP  P11 P11_c01.jpg scan_box=1214,748,1424,842 size=700x313
2026-12-02 12:54:23 UTC  CROP  P12 P12_c01.jpg scan_box=287,906,626,1013 size=700x221
2026-12-02 12:54:23 UTC  CROP  P13 P13_c01.jpg scan_box=1273,888,1410,971 size=700x424
2026-12-02 12:54:23 UTC  CROP  P14 P14_c01.jpg scan_box=685,1048,1103,1130 size=700x137
2026-12-02 12:54:23 UTC  CROP  P14 P14_c02.jpg scan_box=1120,1019,1501,1131 size=700x206
2026-12-02 12:54:24 UTC  CROP  P14 P14_c03.jpg scan_box=1151,1141,1497,1269 size=700x259
2026-12-02 12:54:24 UTC  CROP  P16 P16_c01.jpg scan_box=486,1191,600,1272 size=700x497
2026-12-02 12:54:24 UTC  CROP  P17 P17_c01.jpg scan_box=865,1798,1126,1909 size=700x298
2026-12-02 12:54:25 UTC  CROP  P18 P18_c01.jpg scan_box=452,1902,838,2030 size=700x232
2026-12-02 12:55:50 UTC  READINGS  places=13 letters=26 seen_sha256=e778c42849dfd3104652c907b867afeefef7e81e996778421c54ddb6ea7528d0
2026-12-02 12:57:29 UTC  CROP  X01 X01_c01.jpg scan_box=605,1275,1208,1386 size=700x129 on=page.jpg
2026-12-02 12:58:55 UTC  APPLY  places=13 changed=4 page_sha256=fab6f22933b2bae86cd0f7dee36c5754746608854bd8c1d298ab9312ed17a7a4 answers_sha256=685d233797f0ef97d07727c161a3fc0109bbd4c23af0bd14f2a942ed776df162 unknown_commands=0
2026-12-02 12:58:55 UTC  DONE  all conditions hold
2026-12-02 13:14:22 UTC  DONE  all conditions hold
```
