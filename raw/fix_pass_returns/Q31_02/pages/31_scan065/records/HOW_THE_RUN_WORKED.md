# How the run worked: Q31_02_31_065

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q31_02_31_065

Page: cote 31, scan 65. Written by tools/done.py from out/progress.log, 2026-12-02 12:05:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SKELETON | 6 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 9 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 7 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:51:10 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=21
2026-12-02 11:53:04 UTC  CROP  P03 P03_c01.jpg scan_box=644,412,816,482 size=700x285
2026-12-02 11:53:05 UTC  CROP  P04 P04_c01.jpg scan_box=888,426,964,473 size=700x433
2026-12-02 11:53:05 UTC  CROP  P06 P06_c01.jpg scan_box=696,469,1189,550 size=700x115
2026-12-02 11:53:06 UTC  CROP  P09 P09_c01.jpg scan_box=1037,736,1324,814 size=700x190
2026-12-02 11:53:06 UTC  CROP  P11 P11_c01.jpg scan_box=409,1060,692,1145 size=700x210
2026-12-02 11:53:07 UTC  CROP  P12 P12_c01.jpg scan_box=1295,1037,1564,1187 size=700x390
2026-12-02 11:53:07 UTC  CROP  P13 P13_c01.jpg scan_box=782,1207,965,1291 size=700x321
2026-12-02 11:53:08 UTC  CROP  P14 P14_c01.jpg scan_box=568,1458,861,1544 size=700x205
2026-12-02 11:53:08 UTC  CROP  P14 P14_c02.jpg scan_box=478,1537,1028,1622 size=700x108
2026-12-02 11:53:09 UTC  CROP  P16 P16_c01.jpg scan_box=519,1685,723,1751 size=700x226 on=G05
2026-12-02 11:53:09 UTC  CROP  P17 P17_c01.jpg scan_box=292,1779,513,1860 size=700x257 on=G05
2026-12-02 11:53:10 UTC  CROP  P19 P19_c01.jpg scan_box=394,1845,705,1935 size=700x203
2026-12-02 11:53:10 UTC  CROP  P20 P20_c01.jpg scan_box=864,1804,1035,1878 size=700x303
2026-12-02 11:53:11 UTC  CROP  P21 P21_c01.jpg scan_box=874,1962,1472,2162 size=700x234
2026-12-02 11:53:11 UTC  CROP  P22 P22_c01.jpg scan_box=111,1970,594,2156 size=700x270 on=page.jpg
2026-12-02 11:53:12 UTC  CROP  X01 X01_c01.jpg scan_box=1393,408,1517,475 size=700x378 on=G02
2026-12-02 11:55:01 UTC  CROP  P22 P22_c02.jpg scan_box=112,2075,596,2189 size=700x165 on=G05
2026-12-02 11:56:28 UTC  READINGS  places=16 letters=32 seen_sha256=aea1d7342606ab67630d9753f50b5ff7da60cb6fd68a15f2a6cf9f1a9b297532
2026-12-02 11:59:48 UTC  CROP  P22 P22_c03.jpg scan_box=480,2113,577,2169 size=700x404 on=G05
2026-12-02 11:59:48 UTC  CROP  X01 X01_c02.jpg scan_box=401,1854,688,1933 size=700x193 on=G05
2026-12-02 12:03:27 UTC  APPLY  places=16 changed=8 page_sha256=e08a021c701e061d60f73b5c0ee5f4e4ed5a54326e7e47265028cd0c3515633b answers_sha256=36087fed538c8a739adc89bc58c7a77f577a08fa0dafd095afac69a0d03ebe9d unknown_commands=0
2026-12-02 12:03:27 UTC  DONE  all conditions hold
2026-12-02 12:05:30 UTC  DONE  all conditions hold
```
