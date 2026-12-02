# How the run worked: Q100_01_100_050

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q100_01_100_050

Page: cote 100, scan 50. Written by tools/done.py from out/progress.log, 2026-12-02 13:18:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| PLAIN | 2 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 10 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 6 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:52:48 UTC  PLACES  places=10 pictures=6 his=0 placed_by_map=20
2026-12-02 12:53:56 UTC  CROP  P06 P06_c01.jpg scan_box=1475,335,1528,397 size=598x700
2026-12-02 12:53:56 UTC  CROP  P09 P09_c01.jpg scan_box=1217,470,1463,544 size=700x211
2026-12-02 12:53:56 UTC  CROP  P09 P09_c02.jpg scan_box=1422,466,1666,542 size=700x218
2026-12-02 12:53:56 UTC  CROP  P12 P12_c01.jpg scan_box=562,651,783,722 size=700x225
2026-12-02 12:53:57 UTC  CROP  P13 P13_c01.jpg scan_box=389,919,527,1344 size=227x700 on=page.jpg
2026-12-02 12:53:57 UTC  CROP  P13 P13_c02.jpg scan_box=695,1106,862,1280 size=672x700
2026-12-02 12:53:57 UTC  CROP  P16 P16_c01.jpg scan_box=1166,1403,1358,1465 size=700x226
2026-12-02 12:53:57 UTC  CROP  P18 P18_c01.jpg scan_box=1017,1677,1088,1731 size=700x532
2026-12-02 12:53:58 UTC  CROP  P19 P19_c01.jpg scan_box=635,1933,704,2020 size=555x700
2026-12-02 12:53:58 UTC  CROP  P21 P21_c01.jpg scan_box=1206,458,1673,554 size=700x144 on=page.jpg
2026-12-02 12:54:58 UTC  READINGS  places=10 letters=20 seen_sha256=90e7c5c4acb6bf838a182c30290f4756dfa5ca32e162a6a97d448d2e4b625031
2026-12-02 12:56:07 UTC  CROP  P13 P13_c03.jpg scan_box=457,1239,749,1310 size=700x170
2026-12-02 12:56:08 UTC  CROP  X01 X01_c01.jpg scan_box=225,1519,508,1588 size=700x171 on=page.jpg
2026-12-02 12:56:08 UTC  CROP  X02 X02_c01.jpg scan_box=231,1957,425,2031 size=700x267 on=G06
2026-12-02 12:56:57 UTC  CROP  X01 X01_c02.jpg scan_box=360,1968,427,2018 size=700x522 on=G06
2026-12-02 12:57:52 UTC  APPLY  places=10 changed=3 page_sha256=906728a82f4de4b1c78b90001f1f8e34a2228342f560fc1168442bfdf108214e answers_sha256=39ae161dd177df650e8605c138553974bf401bab54e89f1256880bccd8a3e38e unknown_commands=0
2026-12-02 12:57:53 UTC  DONE  all conditions hold
2026-12-02 13:18:11 UTC  APPLY  places=10 changed=3 page_sha256=906728a82f4de4b1c78b90001f1f8e34a2228342f560fc1168442bfdf108214e answers_sha256=057a0ecaa3449fb4af970489fabab9024c20c450c89d3b613abd57755307e1c9 unknown_commands=0
2026-12-02 13:18:11 UTC  DONE  all conditions hold
2026-12-02 13:18:41 UTC  DONE  all conditions hold
```
