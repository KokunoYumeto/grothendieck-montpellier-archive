# How the run worked: Q131_03_131_027

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q131_03_131_027

Page: cote 131, scan 27. Written by tools/done.py from out/progress.log, 2026-12-02 12:05:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SKELETON | 3 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 14 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 11 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:50:36 UTC  PLACES  places=19 pictures=5 his=0 placed_by_map=38
2026-12-02 11:52:00 UTC  CROP  P01 P01_c01.jpg scan_box=389,168,553,273 size=700x448
2026-12-02 11:52:00 UTC  CROP  P02 P02_c01.jpg scan_box=565,154,1243,260 size=700x109
2026-12-02 11:52:01 UTC  CROP  P05 P05_c01.jpg scan_box=1411,295,1683,441 size=700x376
2026-12-02 11:52:01 UTC  CROP  P06 P06_c01.jpg scan_box=800,391,906,466 size=700x495
2026-12-02 11:52:01 UTC  CROP  P07 P07_c01.jpg scan_box=945,391,1300,472 size=700x160
2026-12-02 11:52:01 UTC  CROP  P08 P08_c01.jpg scan_box=334,506,416,581 size=700x640
2026-12-02 11:52:01 UTC  CROP  P10 P10_c01.jpg scan_box=1011,610,1179,681 size=700x296
2026-12-02 11:52:02 UTC  CROP  P12 P12_c01.jpg scan_box=317,804,633,906 size=700x226
2026-12-02 11:52:02 UTC  CROP  P16 P16_c01.jpg scan_box=1060,920,1220,994 size=700x324
2026-12-02 11:52:02 UTC  CROP  P18 P18_c01.jpg scan_box=369,1119,457,1196 size=700x612
2026-12-02 11:52:02 UTC  CROP  P23 P23_c01.jpg scan_box=937,1412,1273,1500 size=700x183
2026-12-02 11:52:02 UTC  CROP  P24 P24_c01.jpg scan_box=1286,1401,1564,1492 size=700x229
2026-12-02 11:52:03 UTC  CROP  P27 P27_c01.jpg scan_box=1383,1533,1634,1612 size=700x220
2026-12-02 11:52:03 UTC  CROP  P28 P28_c01.jpg scan_box=755,1613,907,1698 size=700x391
2026-12-02 11:52:03 UTC  CROP  P31 P31_c01.jpg scan_box=1128,1712,1216,1777 size=700x517
2026-12-02 11:52:03 UTC  CROP  P33 P33_c01.jpg scan_box=1051,1789,1138,1856 size=700x539
2026-12-02 11:52:03 UTC  CROP  P34 P34_c01.jpg scan_box=1315,1767,1599,1855 size=700x217
2026-12-02 11:52:03 UTC  CROP  P36 P36_c01.jpg scan_box=786,1941,984,2022 size=700x286
2026-12-02 11:52:04 UTC  CROP  P36 P36_c02.jpg scan_box=1008,1938,1206,2020 size=700x290
2026-12-02 11:54:16 UTC  READINGS  places=19 letters=38 seen_sha256=fc54c7c36b60b9cee135b0d1c0eea343c17599dc2b755e47817247af7c68384e
2026-12-02 11:57:39 UTC  CROP  P07 P07_c02.jpg scan_box=813,374,1301,473 size=700x142 on=G02
2026-12-02 11:57:40 UTC  CROP  P36 P36_c03.jpg scan_box=1466,1851,1684,1943 size=700x295 on=page.jpg
2026-12-02 11:57:40 UTC  CROP  P36 P36_c04.jpg scan_box=595,1924,863,2023 size=700x259 on=page.jpg
2026-12-02 12:00:02 UTC  APPLY-STOPPED  out/extra.tsv, row 1: the text under `before` stands 3 times in sealed/base.tex; give a stretch that stands there once, copied exactly (a word or two beside it as they stand, in both columns).
2026-12-02 12:00:53 UTC  APPLY-STOPPED  out/extra.tsv, row 1: the text under `before` stands 3 times in sealed/base.tex; give a stretch that stands there once, copied exactly (a word or two beside it as they stand, in both columns).
2026-12-02 12:01:19 UTC  APPLY  places=19 changed=8 page_sha256=ffd511d5d99c51b38979dad31c1f8ab1bfeb2c4007f606d9c702a3f90d3cd905 answers_sha256=7e8c7a3481388558e4500988fdc026d0cd7b62a8fc91835eb14cc30426cf1e9f unknown_commands=0
2026-12-02 12:01:19 UTC  DONE  all conditions hold
2026-12-02 12:05:10 UTC  DONE  all conditions hold
```
