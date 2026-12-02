# How the run worked: Q133_04_133_028

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q133_04_133_028

Page: cote 133, scan 28. Written by tools/done.py from out/progress.log, 2026-12-02 13:28:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 8 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:04:38 UTC  PLACES  places=12 pictures=6 his=0 placed_by_map=15
2026-12-02 13:06:18 UTC  CROP  P01 P01_c01.jpg scan_box=509,170,646,316 size=657x700
2026-12-02 13:06:18 UTC  CROP  P01 P01_c02.jpg scan_box=748,182,984,317 size=700x400
2026-12-02 13:06:18 UTC  CROP  P02 P02_c01.jpg scan_box=441,411,829,511 size=700x180
2026-12-02 13:06:19 UTC  CROP  P02 P02_c02.jpg scan_box=1215,415,1637,532 size=700x194
2026-12-02 13:06:19 UTC  CROP  P03 P03_c01.jpg scan_box=425,540,704,665 size=700x314
2026-12-02 13:06:19 UTC  CROP  P04 P04_c01.jpg scan_box=1148,519,1441,668 size=700x356
2026-12-02 13:06:19 UTC  CROP  P05 P05_c01.jpg scan_box=621,819,951,1020 size=700x426
2026-12-02 13:06:19 UTC  CROP  P05 P05_c02.jpg scan_box=1014,791,1671,934 size=700x152
2026-12-02 13:06:20 UTC  CROP  P06 P06_c01.jpg scan_box=770,1058,1200,1192 size=700x218
2026-12-02 13:07:18 UTC  CROP  P08 P08_c01.jpg scan_box=1123,1392,1546,1529 size=700x227
2026-12-02 13:07:18 UTC  CROP  P11 P11_c01.jpg scan_box=1117,1695,1441,1822 size=700x274
2026-12-02 13:07:18 UTC  CROP  P12 P12_c01.jpg scan_box=940,1821,1303,1920 size=700x191
2026-12-02 13:07:18 UTC  CROP  P13 P13_c01.jpg scan_box=794,1908,1165,1971 size=700x119
2026-12-02 13:07:19 UTC  CROP  P13 P13_c02.jpg scan_box=1153,1902,1632,1973 size=700x104
2026-12-02 13:07:19 UTC  CROP  P14 P14_c01.jpg scan_box=511,2145,1152,2240 size=700x104
2026-12-02 13:07:19 UTC  CROP  P14 P14_c02.jpg scan_box=1167,2142,1689,2247 size=700x141
2026-12-02 13:07:19 UTC  CROP  P14 P14_c03.jpg scan_box=400,2207,860,2271 size=700x97
2026-12-02 13:07:20 UTC  CROP  P16 P16_c01.jpg scan_box=8,696,457,1017 size=700x500 on=page.jpg
2026-12-02 13:07:20 UTC  CROP  P16 P16_c02.jpg scan_box=22,945,438,1262 size=700x533
2026-12-02 13:07:20 UTC  CROP  X01 X01_c01.jpg scan_box=779,1208,894,1294 size=700x523 on=G03
2026-12-02 13:08:32 UTC  READINGS  places=12 letters=21 seen_sha256=7d01ccc71b48a20bc0013f7847857018ee2360dfba5b041603c411e06f73fe12
2026-12-02 13:12:03 UTC  APPLY  places=12 changed=6 page_sha256=42858b9a41c1720b4fd0e4893c32b76479464d8c08507a16b5d6fc181f8ffe3a answers_sha256=20f22ca9e6a15cb169b9dd003936a96baa8761e65e335150f8356227f7ea3bc1 unknown_commands=0
2026-12-02 13:12:03 UTC  DONE  all conditions hold
2026-12-02 13:28:56 UTC  DONE  all conditions hold
```
