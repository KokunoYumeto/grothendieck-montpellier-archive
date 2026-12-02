# How the run worked: P79_19_79_216

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_19_79_216

Page: cote 79, scan 216. Written by tools/done.py from out/progress.log, 2026-12-02 08:28:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 2 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 7 |
| low | 4 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:12:12 UTC  PLACES  places=17 pictures=4 his=0 placed_by_map=21
2026-12-02 08:18:52 UTC  CROP  P01 P01_c01.jpg scan_box=484,117,725,203 size=700x250
2026-12-02 08:18:53 UTC  CROP  P01 P01_c02.jpg scan_box=982,116,1103,195 size=700x457
2026-12-02 08:18:53 UTC  CROP  P02 P02_c01.jpg scan_box=377,193,939,295 size=700x127
2026-12-02 08:18:53 UTC  CROP  P04 P04_c01.jpg scan_box=1295,283,1659,364 size=700x156
2026-12-02 08:18:53 UTC  CROP  P05 P05_c01.jpg scan_box=339,372,634,454 size=700x195
2026-12-02 08:18:53 UTC  CROP  P06 P06_c01.jpg scan_box=1296,597,1616,701 size=700x228
2026-12-02 08:18:53 UTC  CROP  P08 P08_c01.jpg scan_box=1381,724,1492,793 size=700x435
2026-12-02 08:18:53 UTC  CROP  P10 P10_c01.jpg scan_box=1341,898,1427,986 size=684x700
2026-12-02 08:18:54 UTC  CROP  P11 P11_c01.jpg scan_box=1563,924,1665,1005 size=700x556
2026-12-02 08:18:54 UTC  CROP  P12 P12_c01.jpg scan_box=1150,1205,1486,1303 size=700x204 on=G03
2026-12-02 08:18:54 UTC  CROP  P13 P13_c01.jpg scan_box=471,1339,547,1462 size=433x700
2026-12-02 08:18:54 UTC  CROP  P14 P14_c01.jpg scan_box=669,1399,931,1503 size=700x278
2026-12-02 08:18:54 UTC  CROP  P15 P15_c01.jpg scan_box=548,1538,757,1666 size=700x429
2026-12-02 08:18:54 UTC  CROP  P15 P15_c02.jpg scan_box=812,1505,1144,1654 size=700x314
2026-12-02 08:18:55 UTC  CROP  P15 P15_c03.jpg scan_box=1231,1472,1547,1586 size=700x253
2026-12-02 08:18:55 UTC  CROP  P16 P16_c01.jpg scan_box=413,1670,772,1744 size=700x144
2026-12-02 08:18:55 UTC  CROP  P17 P17_c01.jpg scan_box=418,1759,510,1841 size=700x624
2026-12-02 08:18:55 UTC  CROP  P18 P18_c01.jpg scan_box=634,1794,1040,1943 size=700x257
2026-12-02 08:18:55 UTC  CROP  P19 P19_c01.jpg scan_box=290,2006,1026,2170 size=700x156
2026-12-02 08:18:55 UTC  CROP  P20 P20_c01.jpg scan_box=1056,1928,1574,2013 size=700x115
2026-12-02 08:18:56 UTC  CROP  P21 P21_c01.jpg scan_box=732,2146,1197,2282 size=700x205
2026-12-02 08:19:58 UTC  READINGS  places=17 letters=32 seen_sha256=761675b6a1ae61d423e0efd7a43e1b58480ddb2c74acc8ce4cc335f8f180ffec
2026-12-02 08:21:15 UTC  CROP  P04 P04_c02.jpg scan_box=1515,289,1653,351 size=700x314
2026-12-02 08:22:45 UTC  APPLY  places=17 changed=5 page_sha256=b0b08f2662ab98dde71d25e5e431fcb7b5aa1ea1188f9ed81ee80f0f6e7ea02a answers_sha256=ddf75f19b4671018ba11b70b5c78073d3f3e9555bed160bbebaaa503e3ffda0d unknown_commands=0
2026-12-02 08:22:45 UTC  DONE  all conditions hold
2026-12-02 08:28:40 UTC  DONE  all conditions hold
```
