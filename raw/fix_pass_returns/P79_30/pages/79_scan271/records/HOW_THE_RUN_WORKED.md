# How the run worked: P79_30_79_271

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_30_79_271

Page: cote 79, scan 271. Written by tools/done.py from out/progress.log, 2026-12-02 08:31:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 3 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 6 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:16:52 UTC  PLACES  places=12 pictures=3 his=0 placed_by_map=17
2026-12-02 08:17:42 UTC  CROP  P03 P03_c01.jpg scan_box=743,161,1136,230 size=700x123
2026-12-02 08:17:42 UTC  CROP  P05 P05_c01.jpg scan_box=711,298,903,370 size=700x262
2026-12-02 08:17:43 UTC  CROP  P05 P05_c02.jpg scan_box=1367,297,1667,366 size=700x161
2026-12-02 08:17:43 UTC  CROP  P05 P05_c03.jpg scan_box=1249,368,1490,438 size=700x203
2026-12-02 08:17:43 UTC  CROP  P06 P06_c01.jpg scan_box=506,506,889,595 size=700x163
2026-12-02 08:17:43 UTC  CROP  P06 P06_c02.jpg scan_box=928,504,1203,589 size=700x216
2026-12-02 08:17:43 UTC  CROP  P07 P07_c01.jpg scan_box=713,628,1282,708 size=700x98
2026-12-02 08:17:43 UTC  CROP  P08 P08_c01.jpg scan_box=619,740,806,808 size=700x255
2026-12-02 08:17:44 UTC  CROP  P10 P10_c01.jpg scan_box=412,836,663,914 size=700x218
2026-12-02 08:17:44 UTC  CROP  P11 P11_c01.jpg scan_box=1166,780,1433,876 size=700x252
2026-12-02 08:17:44 UTC  CROP  P12 P12_c01.jpg scan_box=328,908,649,1009 size=700x220
2026-12-02 08:17:44 UTC  CROP  P13 P13_c01.jpg scan_box=940,837,1163,916 size=700x248
2026-12-02 08:17:44 UTC  CROP  P14 P14_c01.jpg scan_box=1272,846,1433,920 size=700x322
2026-12-02 08:17:44 UTC  CROP  P16 P16_c01.jpg scan_box=695,1171,758,1239 size=649x700
2026-12-02 08:17:44 UTC  CROP  P17 P17_c01.jpg scan_box=1218,1123,1323,1190 size=700x447
2026-12-02 08:19:12 UTC  READINGS  places=12 letters=24 seen_sha256=f8b6df5508e0659727eca5c3294f5ef4a1580456d4fe5087adc14776c3a0b537
2026-12-02 08:21:50 UTC  APPLY  places=12 changed=5 page_sha256=e3863bc8654dded7ea101355245774d865096c28d288835d7e17d43b9e7ea343 answers_sha256=12e6d23cb0f57b983b5771292864f178afee74d5c78901921747672ec15218c2 unknown_commands=0
2026-12-02 08:21:50 UTC  DONE  all conditions hold
2026-12-02 08:31:02 UTC  DONE  all conditions hold
```
