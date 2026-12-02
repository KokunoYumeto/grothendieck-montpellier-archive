# How the run worked: P84_02_84_012

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P84_02_84_012

Page: cote 84, scan 12. Written by tools/done.py from out/progress.log, 2026-12-02 08:29:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| changed, without a close-up | 1 |
| kept, on a close-up | 10 |
| kept, without a close-up | 1 |

Changed without a close-up: P04 (none (G01 x0.92)).

## The log

```
2026-12-02 08:06:20 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=24
2026-12-02 08:08:00 UTC  CROP  P01 P01_c01.jpg scan_box=1033,41,1114,133 size=616x700
2026-12-02 08:08:01 UTC  CROP  P02 P02_c01.jpg scan_box=1421,155,1629,233 size=700x262
2026-12-02 08:08:01 UTC  CROP  P03 P03_c01.jpg scan_box=738,184,919,277 size=700x360
2026-12-02 08:08:01 UTC  CROP  P05 P05_c01.jpg scan_box=534,541,838,644 size=700x237
2026-12-02 08:08:01 UTC  CROP  P05 P05_c02.jpg scan_box=1242,412,1346,491 size=700x532
2026-12-02 08:08:01 UTC  CROP  P05 P05_c03.jpg scan_box=1375,442,1548,597 size=700x627
2026-12-02 08:08:01 UTC  CROP  P06 P06_c01.jpg scan_box=228,729,469,878 size=700x433
2026-12-02 08:08:01 UTC  CROP  P08 P08_c01.jpg scan_box=225,1060,401,1125 size=700x259
2026-12-02 08:08:02 UTC  CROP  P09 P09_c01.jpg scan_box=552,1042,655,1102 size=700x408
2026-12-02 08:08:02 UTC  CROP  P11 P11_c01.jpg scan_box=220,1162,357,1236 size=700x378
2026-12-02 08:08:02 UTC  CROP  P13 P13_c01.jpg scan_box=1053,1102,1352,1191 size=700x208
2026-12-02 08:08:02 UTC  CROP  P17 P17_c01.jpg scan_box=476,1295,633,1357 size=700x276
2026-12-02 08:08:02 UTC  CROP  P18 P18_c01.jpg scan_box=827,1278,895,1344 size=700x679
2026-12-02 08:08:02 UTC  CROP  P19 P19_c01.jpg scan_box=1405,1257,1580,1336 size=700x316
2026-12-02 08:08:03 UTC  CROP  P22 P22_c01.jpg scan_box=806,1927,1017,2026 size=700x328
2026-12-02 08:08:03 UTC  CROP  P23 P23_c01.jpg scan_box=194,2275,411,2325 size=700x161
2026-12-02 08:08:03 UTC  CROP  P25 P25_c01.jpg scan_box=11,891,292,1403 size=384x700
2026-12-02 08:08:03 UTC  CROP  P25 P25_c02.jpg scan_box=11,435,292,931 size=397x700
2026-12-02 08:08:03 UTC  CROP  P25 P25_c03.jpg scan_box=11,11,292,476 size=423x700
2026-12-02 08:09:59 UTC  CROP  P16 P16_c01.jpg scan_box=196,1301,630,1392 size=700x147
2026-12-02 08:10:41 UTC  READINGS  places=17 letters=34 seen_sha256=e2106de1fc4629027c9d3604af837cb6cb8e846b88daf69cbe907a9aeffbc534
2026-12-02 08:13:08 UTC  APPLY  places=17 changed=6 page_sha256=a34238c27cbea6e0821461061e8f6911465bfba8d7d9d89b9ed4d561cb32cfc4 answers_sha256=a5404d4f6ae600b49d052dbbc1eddc9e1c6053bbecfac8ec7403c909125c062e unknown_commands=0
2026-12-02 08:13:08 UTC  DONE  all conditions hold
2026-12-02 08:29:05 UTC  DONE  all conditions hold
```
