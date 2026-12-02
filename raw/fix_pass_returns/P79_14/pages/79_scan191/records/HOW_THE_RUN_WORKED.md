# How the run worked: P79_14_79_191

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_14_79_191

Page: cote 79, scan 191. Written by tools/done.py from out/progress.log, 2026-12-02 08:33:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 8 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 6 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 13 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:04:05 UTC  PLACES  places=20 pictures=3 his=0 placed_by_map=26
2026-12-02 08:06:21 UTC  CROP  P02 P02_c01.jpg scan_box=544,201,753,288 size=700x291
2026-12-02 08:06:21 UTC  CROP  P02 P02_c02.jpg scan_box=835,194,1181,290 size=700x194
2026-12-02 08:06:21 UTC  CROP  P03 P03_c01.jpg scan_box=783,294,963,378 size=700x327
2026-12-02 08:06:21 UTC  CROP  P05 P05_c01.jpg scan_box=416,364,703,457 size=700x227
2026-12-02 08:06:21 UTC  CROP  P05 P05_c02.jpg scan_box=470,427,689,556 size=700x412
2026-12-02 08:06:22 UTC  CROP  P06 P06_c01.jpg scan_box=283,642,411,709 size=700x366
2026-12-02 08:06:22 UTC  CROP  P07 P07_c01.jpg scan_box=1533,559,1637,649 size=700x606
2026-12-02 08:06:22 UTC  CROP  P08 P08_c01.jpg scan_box=527,730,734,856 size=700x426
2026-12-02 08:06:22 UTC  CROP  P08 P08_c02.jpg scan_box=768,699,1232,819 size=700x181
2026-12-02 08:06:22 UTC  CROP  P09 P09_c01.jpg scan_box=466,920,860,1043 size=700x219
2026-12-02 08:06:22 UTC  CROP  P10 P10_c01.jpg scan_box=556,1000,1046,1127 size=700x181
2026-12-02 08:06:22 UTC  CROP  P11 P11_c01.jpg scan_box=500,1076,1053,1213 size=700x173
2026-12-02 08:06:23 UTC  CROP  P15 P15_c01.jpg scan_box=1132,1196,1282,1313 size=700x546
2026-12-02 08:06:23 UTC  CROP  P16 P16_c01.jpg scan_box=1353,1194,1655,1300 size=700x246
2026-12-02 08:06:23 UTC  CROP  P17 P17_c01.jpg scan_box=878,1337,1081,1444 size=700x369
2026-12-02 08:06:23 UTC  CROP  P18 P18_c01.jpg scan_box=498,1419,816,1565 size=700x321
2026-12-02 08:06:23 UTC  CROP  P18 P18_c02.jpg scan_box=874,1408,1168,1506 size=700x233
2026-12-02 08:06:23 UTC  CROP  P18 P18_c03.jpg scan_box=1184,1367,1643,1510 size=700x218
2026-12-02 08:06:23 UTC  CROP  P19 P19_c01.jpg scan_box=248,1540,1031,1664 size=700x111
2026-12-02 08:06:24 UTC  CROP  P20 P20_c01.jpg scan_box=688,1604,1128,1767 size=700x259
2026-12-02 08:06:24 UTC  CROP  P20 P20_c02.jpg scan_box=500,1666,651,1760 size=700x436
2026-12-02 08:06:24 UTC  CROP  P21 P21_c01.jpg scan_box=588,1778,715,1882 size=700x573
2026-12-02 08:06:24 UTC  CROP  P22 P22_c01.jpg scan_box=619,1894,756,2087 size=497x700
2026-12-02 08:06:24 UTC  CROP  P22 P22_c02.jpg scan_box=1372,1817,1631,1910 size=700x251
2026-12-02 08:06:24 UTC  CROP  P23 P23_c01.jpg scan_box=878,2020,1082,2109 size=700x305
2026-12-02 08:06:24 UTC  CROP  P24 P24_c01.jpg scan_box=1280,2073,1674,2154 size=700x144
2026-12-02 08:06:25 UTC  CROP  P27 P27_c01.jpg scan_box=49,1294,232,1553 size=495x700 on=G02
2026-12-02 08:09:16 UTC  READINGS  places=20 letters=40 seen_sha256=4064c51b1adea641e74d9c39625f34d6b8243e2ae16badf16f408d7736665c10
2026-12-02 08:14:07 UTC  APPLY  places=20 changed=12 page_sha256=91ba40b956ec8af1135c92f9e560caa6d48a497caca1773d52ffc2d7ef1cd579 answers_sha256=adf31456c9959ab91721447ab2162a0ed3b3777a54fe9da194617eea6499cd1c unknown_commands=1
2026-12-02 08:14:08 UTC  DONE  all conditions hold
2026-12-02 08:32:45 UTC  APPLY  places=20 changed=12 page_sha256=fe0a42c6b6d9a5a2702a1070a58fd3fe0c59745d9bc44bb1b98e911ac667ce3c answers_sha256=d1cb1ad973a9ec80ee7a7e4314bf684705a9ef40ce03fe02bd57b2a9a6d242f2 unknown_commands=0
2026-12-02 08:32:45 UTC  DONE  all conditions hold
2026-12-02 08:33:56 UTC  DONE  all conditions hold
```
