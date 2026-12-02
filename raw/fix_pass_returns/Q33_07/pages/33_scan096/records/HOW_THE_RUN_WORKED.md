# How the run worked: Q33_07_33_096

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q33_07_33_096

Page: cote 33, scan 96. Written by tools/done.py from out/progress.log, 2026-12-02 13:04:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:26:48 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=8
2026-12-02 12:27:51 UTC  CROP  P01 P01_c01.jpg scan_box=685,57,859,157 size=700x402
2026-12-02 12:27:51 UTC  CROP  P01 P01_c02.jpg scan_box=1029,55,1208,248 size=649x700
2026-12-02 12:27:51 UTC  CROP  P02 P02_c01.jpg scan_box=105,139,388,316 size=700x438
2026-12-02 12:27:52 UTC  CROP  P03 P03_c01.jpg scan_box=180,514,457,605 size=700x230
2026-12-02 12:27:52 UTC  CROP  P03 P03_c02.jpg scan_box=1002,497,1225,586 size=700x279
2026-12-02 12:27:52 UTC  CROP  P04 P04_c01.jpg scan_box=588,770,895,911 size=700x321
2026-12-02 12:27:52 UTC  CROP  P04 P04_c02.jpg scan_box=1202,1021,1688,1085 size=700x92 on=G03
2026-12-02 12:27:53 UTC  CROP  P05 P05_c01.jpg scan_box=1190,1225,1489,1332 size=700x251
2026-12-02 12:27:53 UTC  CROP  P05 P05_c02.jpg scan_box=1194,1061,1479,1170 size=700x268
2026-12-02 12:27:53 UTC  CROP  P06 P06_c01.jpg scan_box=1030,1411,1247,1512 size=700x326
2026-12-02 12:27:53 UTC  CROP  P06 P06_c02.jpg scan_box=900,1531,1102,1747 size=655x700
2026-12-02 12:27:53 UTC  CROP  P07 P07_c01.jpg scan_box=859,1788,1329,1932 size=700x214
2026-12-02 12:27:54 UTC  CROP  P07 P07_c02.jpg scan_box=1459,1823,1587,1936 size=700x618
2026-12-02 12:27:54 UTC  CROP  P08 P08_c01.jpg scan_box=1178,2070,1488,2166 size=700x217
2026-12-02 12:28:54 UTC  READINGS  places=8 letters=15 seen_sha256=d7468895e3c5226feeb74a5699f971c59a7a90027e5dc886ac28c8d43cb92f59
2026-12-02 12:29:59 UTC  CROP  P06 P06_c03.jpg scan_box=1101,1800,1268,1916 size=700x486
2026-12-02 12:31:09 UTC  APPLY  places=8 changed=7 page_sha256=fec65cf8863ea2627951ad4903eaf7829dcf24f4e359c90cc080a2c24455a8dc answers_sha256=14f7d4d5d3bd8ded07f1d8006d6492bdfb889f2d75d51bd191d14811a5f6d783 unknown_commands=0
2026-12-02 12:31:09 UTC  DONE  all conditions hold
2026-12-02 13:04:27 UTC  DONE  all conditions hold
```
