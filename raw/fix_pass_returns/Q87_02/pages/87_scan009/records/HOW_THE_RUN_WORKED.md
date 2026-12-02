# How the run worked: Q87_02_87_009

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q87_02_87_009

Page: cote 87, scan 9. Written by tools/done.py from out/progress.log, 2026-12-02 13:30:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:25:44 UTC  PLACES  places=12 pictures=6 his=0 placed_by_map=17
2026-12-02 12:35:14 UTC  CROP  P02 P02_c01.jpg scan_box=514,339,763,444 size=700x295
2026-12-02 12:35:14 UTC  CROP  P03 P03_c01.jpg scan_box=1362,410,1579,527 size=700x377
2026-12-02 12:35:14 UTC  CROP  P05 P05_c01.jpg scan_box=863,759,968,836 size=700x513
2026-12-02 12:35:14 UTC  CROP  P06 P06_c01.jpg scan_box=994,724,1138,821 size=700x472
2026-12-02 12:35:15 UTC  CROP  P07 P07_c01.jpg scan_box=1034,758,1251,835 size=700x248
2026-12-02 12:35:15 UTC  CROP  P08 P08_c01.jpg scan_box=1353,753,1512,843 size=700x396
2026-12-02 12:35:15 UTC  CROP  P10 P10_c01.jpg scan_box=734,916,916,995 size=700x304
2026-12-02 12:35:15 UTC  CROP  P11 P11_c01.jpg scan_box=898,983,1007,1075 size=700x591
2026-12-02 12:35:15 UTC  CROP  P12 P12_c01.jpg scan_box=1191,1503,1507,1626 size=700x272
2026-12-02 12:35:15 UTC  CROP  P14 P14_c01.jpg scan_box=447,1938,552,2013 size=700x500
2026-12-02 12:35:16 UTC  CROP  P15 P15_c01.jpg scan_box=952,1922,1030,2007 size=642x700
2026-12-02 12:35:16 UTC  CROP  P16 P16_c01.jpg scan_box=1239,2086,1509,2192 size=700x275
2026-12-02 12:37:40 UTC  READINGS  places=12 letters=24 seen_sha256=65daea74aba0762cde52079ddecaeaf0b0eefa8c5d9ebd9f8ad27f7c018c82f3
2026-12-02 12:40:02 UTC  CROP  P02 P02_c02.jpg scan_box=1225,305,1455,404 size=700x301
2026-12-02 12:50:23 UTC  APPLY  places=12 changed=3 page_sha256=e86bbbfe2bcb2ed664363f96ebd2295864e9d9352bc5aaf6a6b25ce3a3f049d8 answers_sha256=bddfb888a9cd9fdde3de42add165797aea32c13e1eed6e485cb28ba9e7f3a2bf unknown_commands=0
2026-12-02 12:50:23 UTC  DONE  all conditions hold
2026-12-02 13:30:28 UTC  DONE  all conditions hold
```
