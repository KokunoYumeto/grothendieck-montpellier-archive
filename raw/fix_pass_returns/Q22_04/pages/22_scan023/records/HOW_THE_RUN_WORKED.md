# How the run worked: Q22_04_22_023

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q22_04_22_023

Page: cote 22, scan 23. Written by tools/done.py from out/progress.log, 2026-12-02 09:53:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 7 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 10 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 12 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 3 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:11:03 UTC  PLACES  places=19 pictures=4 his=0 placed_by_map=25
2026-12-02 09:12:05 UTC  CROP  P01 P01_c01.jpg scan_box=244,56,413,161 size=700x435
2026-12-02 09:12:05 UTC  CROP  P04 P04_c01.jpg scan_box=716,239,1131,352 size=700x191
2026-12-02 09:12:05 UTC  CROP  P05 P05_c01.jpg scan_box=372,515,763,618 size=700x184
2026-12-02 09:12:05 UTC  CROP  P06 P06_c01.jpg scan_box=1382,518,1483,626 size=655x700
2026-12-02 09:12:06 UTC  CROP  P08 P08_c01.jpg scan_box=344,817,502,904 size=700x385
2026-12-02 09:12:06 UTC  CROP  P10 P10_c01.jpg scan_box=581,915,700,984 size=700x406
2026-12-02 09:12:06 UTC  CROP  P11 P11_c01.jpg scan_box=765,896,940,1002 size=700x424
2026-12-02 09:12:06 UTC  CROP  P12 P12_c01.jpg scan_box=1352,996,1661,1099 size=700x233
2026-12-02 09:12:06 UTC  CROP  P13 P13_c01.jpg scan_box=341,1180,572,1299 size=700x361
2026-12-02 09:12:06 UTC  CROP  P13 P13_c02.jpg scan_box=578,1185,835,1295 size=700x300
2026-12-02 09:12:06 UTC  CROP  P14 P14_c01.jpg scan_box=913,1175,1101,1266 size=700x339
2026-12-02 09:12:07 UTC  CROP  P15 P15_c01.jpg scan_box=629,1291,1208,1383 size=700x111
2026-12-02 09:12:07 UTC  CROP  P16 P16_c01.jpg scan_box=450,1384,706,1497 size=700x309
2026-12-02 09:12:07 UTC  CROP  P16 P16_c02.jpg scan_box=778,1388,988,1470 size=700x273
2026-12-02 09:12:07 UTC  CROP  P17 P17_c01.jpg scan_box=1031,1472,1385,1576 size=700x206
2026-12-02 09:12:07 UTC  CROP  P17 P17_c02.jpg scan_box=1397,1483,1561,1588 size=700x448
2026-12-02 09:12:07 UTC  CROP  P18 P18_c01.jpg scan_box=777,1587,1185,1671 size=700x144
2026-12-02 09:12:07 UTC  CROP  P20 P20_c01.jpg scan_box=391,1773,646,1853 size=700x220
2026-12-02 09:12:08 UTC  CROP  P21 P21_c01.jpg scan_box=1106,1779,1538,1856 size=700x125
2026-12-02 09:12:08 UTC  CROP  P23 P23_c01.jpg scan_box=1433,1868,1656,1931 size=700x198
2026-12-02 09:12:08 UTC  CROP  P24 P24_c01.jpg scan_box=530,1934,902,2017 size=700x156
2026-12-02 09:13:50 UTC  CROP  P05 P05_c02.jpg scan_box=683,533,761,585 size=700x467
2026-12-02 09:14:33 UTC  READINGS  places=19 letters=37 seen_sha256=cf65fa2fcc0ee806b69eabce05826257ae09be3f2bd357854c1bd733a5b7d991
2026-12-02 09:18:17 UTC  APPLY  places=19 changed=15 page_sha256=cb8d8926aa2174e4f2b980da6495e02e6e09f3228a6d3e37d4f89ec18b57b412 answers_sha256=6621b36d113c0cbe76ffcafe6ffa4d549c869dc0c6e6663a344e416c4fa1fdc6 unknown_commands=0
2026-12-02 09:18:17 UTC  DONE  all conditions hold
2026-12-02 09:53:41 UTC  DONE  all conditions hold
```
