# How the run worked: Q80_01_80_003

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q80_01_80_003

Page: cote 80, scan 3. Written by tools/done.py from out/progress.log, 2026-12-02 13:28:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 9 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 5 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:50:47 UTC  PLACES  places=11 pictures=7 his=0 placed_by_map=20
2026-12-02 12:52:37 UTC  CROP  P01 P01_c01.jpg scan_box=297,297,579,412 size=700x285
2026-12-02 12:52:37 UTC  CROP  P01 P01_c02.jpg scan_box=607,303,868,420 size=700x314
2026-12-02 12:52:37 UTC  CROP  P02 P02_c01.jpg scan_box=1166,121,1421,353 size=700x637
2026-12-02 12:52:37 UTC  CROP  P03 P03_c01.jpg scan_box=523,980,945,1111 size=700x217 on=G03
2026-12-02 12:52:37 UTC  CROP  P03 P03_c02.jpg scan_box=868,1093,1081,1253 size=700x526 on=G03
2026-12-02 12:52:38 UTC  CROP  P03 P03_c03.jpg scan_box=680,858,1006,960 size=700x219 on=G03
2026-12-02 12:52:38 UTC  CROP  P04 P04_c01.jpg scan_box=102,1234,316,1305 size=700x232 on=G05
2026-12-02 12:52:38 UTC  CROP  P05 P05_c01.jpg scan_box=569,1244,671,1303 size=700x405 on=G05
2026-12-02 12:52:38 UTC  CROP  P10 P10_c01.jpg scan_box=1037,1570,1104,1622 size=700x543
2026-12-02 12:52:38 UTC  CROP  P12 P12_c01.jpg scan_box=1168,1784,1311,1849 size=700x318
2026-12-02 12:52:39 UTC  CROP  P16 P16_c01.jpg scan_box=1252,1979,1484,2048 size=700x208
2026-12-02 12:52:39 UTC  CROP  P17 P17_c01.jpg scan_box=1072,2041,1182,2104 size=700x401 on=G07
2026-12-02 12:52:39 UTC  CROP  P19 P19_c01.jpg scan_box=62,2156,418,2217 size=700x120
2026-12-02 12:53:47 UTC  READINGS  places=11 letters=21 seen_sha256=7b25fa4ac5908a7e68fac7ab3c92713ed48d9a0e1238a6ee21c12c188f266b6c
2026-12-02 12:55:17 UTC  CROP  P19 P19_c02.jpg scan_box=307,1852,772,2026 size=700x262 on=G06
2026-12-02 12:55:18 UTC  CROP  P12 P12_c02.jpg scan_box=187,1535,317,1595 size=700x323 on=G05
2026-12-02 12:56:40 UTC  APPLY  places=11 changed=5 page_sha256=9d53efa423ceb107073d4aa210fb0a76ee60d304c3360f6b6544cc2d1d3aadbd answers_sha256=c55801bba5aba2819944df8151cfb60a72999513827219f884aea18999fd6697 unknown_commands=0
2026-12-02 12:56:41 UTC  DONE  all conditions hold
2026-12-02 13:27:31 UTC  DONE  all conditions hold
2026-12-02 13:28:43 UTC  DONE  all conditions hold
```
