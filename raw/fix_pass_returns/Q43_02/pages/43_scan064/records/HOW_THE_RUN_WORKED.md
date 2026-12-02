# How the run worked: Q43_02_43_064

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q43_02_43_064

Page: cote 43, scan 64. Written by tools/done.py from out/progress.log, 2026-12-02 09:47:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 13 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 9 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 16 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:16:44 UTC  PLACES  places=19 pictures=5 his=0 placed_by_map=21
2026-12-02 09:17:52 UTC  CROP  P01 P01_c01.jpg scan_box=345,47,801,307 size=700x399
2026-12-02 09:17:52 UTC  CROP  P01 P01_c02.jpg scan_box=843,56,1378,197 size=700x184
2026-12-02 09:17:52 UTC  CROP  P03 P03_c01.jpg scan_box=274,383,588,443 size=700x134
2026-12-02 09:17:53 UTC  CROP  P04 P04_c01.jpg scan_box=1060,245,1376,310 size=700x144
2026-12-02 09:17:53 UTC  CROP  P06 P06_c01.jpg scan_box=1038,581,1325,788 size=700x505
2026-12-02 09:17:53 UTC  CROP  P07 P07_c01.jpg scan_box=553,765,1031,901 size=700x199 on=G02
2026-12-02 09:17:53 UTC  CROP  P07 P07_c02.jpg scan_box=356,978,812,1163 size=700x284
2026-12-02 09:17:53 UTC  CROP  P07 P07_c03.jpg scan_box=1026,1195,1542,1330 size=700x183
2026-12-02 09:17:54 UTC  CROP  P09 P09_c01.jpg scan_box=563,1429,896,1540 size=700x233
2026-12-02 09:17:54 UTC  CROP  P10 P10_c01.jpg scan_box=590,1545,1134,1607 size=700x80
2026-12-02 09:17:54 UTC  CROP  P11 P11_c01.jpg scan_box=659,1589,871,1659 size=700x231
2026-12-02 09:17:54 UTC  CROP  P12 P12_c01.jpg scan_box=893,1588,1123,1660 size=700x219
2026-12-02 09:17:54 UTC  CROP  P13 P13_c01.jpg scan_box=597,1661,1257,1732 size=700x75
2026-12-02 09:17:55 UTC  CROP  P14 P14_c01.jpg scan_box=699,1725,1038,1780 size=700x114
2026-12-02 09:17:55 UTC  CROP  P15 P15_c01.jpg scan_box=1145,1710,1354,1767 size=700x191
2026-12-02 09:17:55 UTC  CROP  P16 P16_c01.jpg scan_box=405,1793,1005,1867 size=700x86
2026-12-02 09:17:55 UTC  CROP  P18 P18_c01.jpg scan_box=439,1876,601,1944 size=700x294
2026-12-02 09:17:55 UTC  CROP  P19 P19_c01.jpg scan_box=685,1867,1196,1946 size=700x108
2026-12-02 09:17:55 UTC  CROP  P20 P20_c01.jpg scan_box=455,1972,547,2038 size=700x502
2026-12-02 09:17:56 UTC  CROP  P21 P21_c01.jpg scan_box=601,1966,719,2030 size=700x380
2026-12-02 09:17:56 UTC  CROP  P22 P22_c01.jpg scan_box=168,668,436,833 size=700x431 on=page.jpg
2026-12-02 09:17:56 UTC  CROP  P23 P23_c01.jpg scan_box=1066,1378,1265,1492 size=700x401 on=G04
2026-12-02 09:19:44 UTC  READINGS  places=19 letters=31 seen_sha256=497043cf26df0bd0d28991780a3b0aedeb6307709b3771182e95017e09b1d1de
2026-12-02 09:20:42 UTC  CROP  P06 P06_c02.jpg scan_box=1204,724,1318,793 size=700x424
2026-12-02 09:20:43 UTC  CROP  P13 P13_c02.jpg scan_box=982,1659,1237,1718 size=700x162
2026-12-02 09:22:44 UTC  APPLY  places=19 changed=15 page_sha256=f6c82e313d9f6a38ab8bb87c623cb7b7892b9701149b2e290d15cfb573346dd9 answers_sha256=a90890bd0e65f7aafcb8eb242dbb3050f83f6aad9a88880a7d3eb0d24aad78fb unknown_commands=0
2026-12-02 09:22:45 UTC  DONE  all conditions hold
2026-12-02 09:44:14 UTC  READINGS  places=19 letters=31 seen_sha256=0dd9ce529ae4796d5ef072e09105ce04190b3fbdea7ec31fe95cc87ea3989ddf
2026-12-02 09:44:14 UTC  APPLY  places=19 changed=15 page_sha256=f6c82e313d9f6a38ab8bb87c623cb7b7892b9701149b2e290d15cfb573346dd9 answers_sha256=a90890bd0e65f7aafcb8eb242dbb3050f83f6aad9a88880a7d3eb0d24aad78fb unknown_commands=0
2026-12-02 09:44:14 UTC  DONE  all conditions hold
2026-12-02 09:47:40 UTC  DONE  all conditions hold
```
