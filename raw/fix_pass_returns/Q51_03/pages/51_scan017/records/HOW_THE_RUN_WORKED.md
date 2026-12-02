# How the run worked: Q51_03_51_017

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q51_03_51_017

Page: cote 51, scan 17. Written by tools/done.py from out/progress.log, 2026-12-02 12:05:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:58:21 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=26
2026-12-02 11:59:38 UTC  CROP  P11 P11_c01.jpg scan_box=833,919,921,997 size=700x620
2026-12-02 11:59:38 UTC  CROP  P12 P12_c01.jpg scan_box=980,922,1370,996 size=700x133
2026-12-02 11:59:39 UTC  CROP  P13 P13_c01.jpg scan_box=337,1111,603,1191 size=700x211
2026-12-02 11:59:39 UTC  CROP  P14 P14_c01.jpg scan_box=363,1203,690,1310 size=700x229
2026-12-02 11:59:39 UTC  CROP  P17 P17_c01.jpg scan_box=817,1408,941,1486 size=700x440
2026-12-02 11:59:39 UTC  CROP  P19 P19_c01.jpg scan_box=1040,1590,1696,1699 size=700x116
2026-12-02 11:59:39 UTC  CROP  P21 P21_c01.jpg scan_box=1371,1806,1533,1898 size=700x398
2026-12-02 11:59:39 UTC  CROP  P23 P23_c01.jpg scan_box=1009,2015,1091,2072 size=700x487
2026-12-02 11:59:40 UTC  CROP  P25 P25_c01.jpg scan_box=464,2108,568,2175 size=700x451
2026-12-02 11:59:40 UTC  CROP  P26 P26_c01.jpg scan_box=733,2152,863,2206 size=700x291
2026-12-02 11:59:40 UTC  CROP  X01 X01_c01.jpg scan_box=367,440,486,544 size=700x612 on=G01
2026-12-02 11:59:40 UTC  CROP  X02 X02_c01.jpg scan_box=1510,1688,1626,1773 size=700x513 on=G04
2026-12-02 12:00:56 UTC  READINGS  places=10 letters=19 seen_sha256=f45e47931c4ba1044d5eca0706cd57e31a4a633fead8a14ef98e3c27e28dd146
2026-12-02 12:04:10 UTC  APPLY  places=10 changed=8 page_sha256=caf6dff5e0ec94bb3302fb885c9619f1aedec6a7d7bfbeb0d2d60bf0a19f0e01 answers_sha256=ee2631d1985d12362020093dc3eaf75197517330becefa2c19641cda07feda98 unknown_commands=0
2026-12-02 12:04:10 UTC  DONE  all conditions hold
2026-12-02 12:05:26 UTC  DONE  all conditions hold
```
