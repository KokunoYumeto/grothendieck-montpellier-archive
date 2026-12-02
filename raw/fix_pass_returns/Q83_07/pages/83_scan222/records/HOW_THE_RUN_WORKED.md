# How the run worked: Q83_07_83_222

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q83_07_83_222

Page: cote 83, scan 222. Written by tools/done.py from out/progress.log, 2026-12-02 12:14:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 7 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:56:12 UTC  PLACES  places=13 pictures=10 his=0 placed_by_map=22
2026-12-02 11:59:24 UTC  CROP  P01 P01_c01.jpg scan_box=357,391,436,443 size=700x461
2026-12-02 11:59:24 UTC  CROP  P02 P02_c01.jpg scan_box=249,494,406,554 size=700x268
2026-12-02 11:59:24 UTC  CROP  P05 P05_c01.jpg scan_box=1483,736,1603,819 size=700x484
2026-12-02 11:59:25 UTC  CROP  P06 P06_c01.jpg scan_box=571,919,805,973 size=700x162
2026-12-02 11:59:25 UTC  CROP  P07 P07_c01.jpg scan_box=625,1024,733,1081 size=700x369
2026-12-02 11:59:25 UTC  CROP  P09 P09_c01.jpg scan_box=275,1077,531,1133 size=700x153
2026-12-02 11:59:25 UTC  CROP  P11 P11_c01.jpg scan_box=424,1337,713,1392 size=700x133
2026-12-02 11:59:25 UTC  CROP  P12 P12_c01.jpg scan_box=1394,1454,1529,1509 size=700x285
2026-12-02 11:59:25 UTC  CROP  P13 P13_c01.jpg scan_box=480,1504,946,1567 size=700x95
2026-12-02 11:59:26 UTC  CROP  P14 P14_c01.jpg scan_box=921,1571,988,1623 size=700x543
2026-12-02 11:59:26 UTC  CROP  P17 P17_c01.jpg scan_box=1581,1939,1659,1994 size=700x494
2026-12-02 11:59:26 UTC  CROP  P18 P18_c01.jpg scan_box=545,2044,627,2097 size=700x452
2026-12-02 11:59:26 UTC  CROP  P21 P21_c01.jpg scan_box=740,2071,1023,2160 size=700x220
2026-12-02 12:02:44 UTC  READINGS  places=13 letters=22 seen_sha256=26074e08382124cdcafca1647d1106546635d4204824275638575f91be067047
2026-12-02 12:05:48 UTC  CROP  X01 X01_c01.jpg scan_box=1222,227,1653,303 size=700x123 on=page.jpg
2026-12-02 12:05:48 UTC  CROP  X02 X02_c01.jpg scan_box=1390,1874,1583,1941 size=700x243 on=G09
2026-12-02 12:07:50 UTC  CROP  X01 X01_c02.jpg scan_box=1510,1231,1664,1294 size=700x286 on=G06
2026-12-02 12:11:36 UTC  APPLY  places=13 changed=14 page_sha256=6e833c27bb070b9431f8e5c93dbee43e30bc3c89bcdc9f09441f87bdd268310e answers_sha256=0b24fdf6cd5d1be318a84f9a21db0882360f665ddc7894b728e2653a970d00c4 unknown_commands=0
2026-12-02 12:11:36 UTC  DONE  all conditions hold
2026-12-02 12:14:21 UTC  DONE  all conditions hold
```
