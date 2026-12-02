# How the run worked: Q148s_04_148_048

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q148s_04_148_048

Page: cote 148, scan 48. Written by tools/done.py from out/progress.log, 2026-12-02 15:46:37 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 4 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 6 |
| low | 4 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:41:31 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=27
2026-12-02 15:42:31 UTC  CROP  P01 P01_c01.jpg scan_box=521,204,745,338 size=700x419
2026-12-02 15:42:31 UTC  CROP  P05 P05_c01.jpg scan_box=741,446,1061,565 size=700x260
2026-12-02 15:42:31 UTC  CROP  P06 P06_c01.jpg scan_box=455,588,741,678 size=700x220
2026-12-02 15:42:31 UTC  CROP  P08 P08_c01.jpg scan_box=790,668,943,761 size=700x425
2026-12-02 15:42:31 UTC  CROP  P09 P09_c01.jpg scan_box=1050,634,1379,735 size=700x215
2026-12-02 15:42:32 UTC  CROP  P13 P13_c01.jpg scan_box=342,1129,546,1236 size=700x367
2026-12-02 15:42:32 UTC  CROP  P18 P18_c01.jpg scan_box=363,1408,487,1539 size=663x700
2026-12-02 15:42:32 UTC  CROP  P18 P18_c02.jpg scan_box=569,1397,860,1484 size=700x209
2026-12-02 15:42:32 UTC  CROP  P19 P19_c01.jpg scan_box=882,1547,1457,1687 size=700x170
2026-12-02 15:42:32 UTC  CROP  P20 P20_c01.jpg scan_box=336,1746,410,1812 size=700x624
2026-12-02 15:42:32 UTC  CROP  P22 P22_c01.jpg scan_box=1462,1683,1589,1745 size=700x342
2026-12-02 15:42:33 UTC  CROP  P23 P23_c01.jpg scan_box=790,1791,856,1894 size=449x700
2026-12-02 15:42:33 UTC  CROP  P24 P24_c01.jpg scan_box=341,1946,567,2033 size=700x269
2026-12-02 15:42:33 UTC  CROP  P03 P03_c01.jpg scan_box=1210,348,1424,449 size=700x330
2026-12-02 15:42:33 UTC  CROP  P25 P25_c01.jpg scan_box=859,2004,1055,2096 size=700x329
2026-12-02 15:43:50 UTC  READINGS  places=13 letters=15 seen_sha256=8c7b9a265e9a001c0ae93c3a813b24b37885b988feb748e2b0b27afbaa5c724f
2026-12-02 15:44:41 UTC  CROP  P18 P18_c03.jpg scan_box=467,1392,571,1500 size=674x700
2026-12-02 15:44:41 UTC  CROP  P15 P15_c01.jpg scan_box=342,1166,543,1227 size=700x212
2026-12-02 15:44:42 UTC  CROP  X01 X01_c01.jpg scan_box=1208,353,1424,452 size=700x321 on=G02
2026-12-02 15:44:42 UTC  CROP  X02 X02_c01.jpg scan_box=536,1688,936,1802 size=700x200 on=G04
2026-12-02 15:46:37 UTC  APPLY  places=13 changed=7 page_sha256=4cd8fdce64a3c92ffa1b8196b04bcf2ee521c3229ecb9d2f96b3350898a6014e answers_sha256=3fdf47eed490ede6d380209b1cf7696673fdfa832eb577c27856f58ad1d8b964 unknown_commands=0
2026-12-02 15:46:37 UTC  DONE  all conditions hold
```
