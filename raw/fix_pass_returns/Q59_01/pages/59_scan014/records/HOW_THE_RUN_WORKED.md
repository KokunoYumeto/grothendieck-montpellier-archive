# How the run worked: Q59_01_59_014

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q59_01_59_014

Page: cote 59, scan 14. Written by tools/done.py from out/progress.log, 2026-12-02 09:50:04 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 31 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 1 |
| SKELETON | 4 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 16 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 8.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 19 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:24:44 UTC  PLACES  places=21 pictures=5 his=0 placed_by_map=25
2026-12-02 09:26:01 UTC  CROP  P01 P01_c01.jpg scan_box=199,81,956,193 size=700x104
2026-12-02 09:26:01 UTC  CROP  P02 P02_c01.jpg scan_box=424,178,787,249 size=700x137
2026-12-02 09:26:02 UTC  CROP  P03 P03_c01.jpg scan_box=815,183,901,237 size=700x440
2026-12-02 09:26:02 UTC  CROP  P04 P04_c01.jpg scan_box=950,182,1001,237 size=649x700
2026-12-02 09:26:02 UTC  CROP  P05 P05_c01.jpg scan_box=1011,182,1151,247 size=700x325
2026-12-02 09:26:02 UTC  CROP  P07 P07_c01.jpg scan_box=1323,172,1554,257 size=700x258
2026-12-02 09:26:02 UTC  CROP  P09 P09_c01.jpg scan_box=261,426,644,522 size=700x175
2026-12-02 09:26:02 UTC  CROP  P09 P09_c02.jpg scan_box=600,418,788,501 size=700x309
2026-12-02 09:26:02 UTC  CROP  P09 P09_c03.jpg scan_box=864,421,1313,509 size=700x137
2026-12-02 09:26:03 UTC  CROP  P10 P10_c01.jpg scan_box=582,536,871,651 size=700x279
2026-12-02 09:26:03 UTC  CROP  P10 P10_c02.jpg scan_box=790,580,1175,670 size=700x164
2026-12-02 09:26:03 UTC  CROP  P11 P11_c01.jpg scan_box=502,700,597,755 size=700x405
2026-12-02 09:26:03 UTC  CROP  P12 P12_c01.jpg scan_box=379,750,910,861 size=700x146
2026-12-02 09:26:03 UTC  CROP  P13 P13_c01.jpg scan_box=512,867,994,1016 size=700x216
2026-12-02 09:26:03 UTC  CROP  P13 P13_c02.jpg scan_box=982,912,1069,968 size=700x451
2026-12-02 09:26:04 UTC  CROP  P14 P14_c01.jpg scan_box=510,1039,585,1127 size=597x700
2026-12-02 09:26:04 UTC  CROP  P15 P15_c01.jpg scan_box=557,1156,903,1280 size=700x251
2026-12-02 09:26:04 UTC  CROP  P15 P15_c02.jpg scan_box=881,1114,1240,1228 size=700x222
2026-12-02 09:26:04 UTC  CROP  P16 P16_c01.jpg scan_box=268,1282,1012,1415 size=700x125
2026-12-02 09:26:04 UTC  CROP  P17 P17_c01.jpg scan_box=273,1382,1027,1487 size=700x97
2026-12-02 09:26:04 UTC  CROP  P17 P17_c02.jpg scan_box=1057,1307,1517,1417 size=700x167
2026-12-02 09:26:04 UTC  CROP  P18 P18_c01.jpg scan_box=290,1546,833,1654 size=700x139
2026-12-02 09:26:05 UTC  CROP  P19 P19_c01.jpg scan_box=1100,1582,1424,1658 size=700x164 on=G05
2026-12-02 09:26:05 UTC  CROP  P20 P20_c01.jpg scan_box=274,1699,475,1774 size=700x261
2026-12-02 09:26:05 UTC  CROP  P21 P21_c01.jpg scan_box=636,1669,940,1786 size=700x269
2026-12-02 09:26:05 UTC  CROP  P22 P22_c01.jpg scan_box=284,1819,547,1908 size=700x237
2026-12-02 09:26:05 UTC  CROP  P22 P22_c02.jpg scan_box=611,1790,931,1910 size=700x262
2026-12-02 09:26:05 UTC  CROP  P23 P23_c01.jpg scan_box=334,2023,770,2115 size=700x148
2026-12-02 09:26:05 UTC  CROP  P25 P25_c01.jpg scan_box=956,2083,1205,2141 size=700x163
2026-12-02 09:26:31 UTC  CROP  P23 P23_c02.jpg scan_box=649,1998,763,2055 size=700x350
2026-12-02 09:26:31 UTC  CROP  P24 P24_c01.jpg scan_box=1188,2031,1444,2124 size=700x254
2026-12-02 09:27:51 UTC  READINGS  places=21 letters=42 seen_sha256=64a4d9461f676555fa3201a17e95b7ccff106ab29df207d4d9831dff65a4a6a5
2026-12-02 09:30:48 UTC  APPLY  places=21 changed=2 page_sha256=53d6cccddf0e2fe6edd7814ca8acef4ab17b6c1c659af476d41a24f25cb12f20 answers_sha256=91ddd82e90485a73b1ba0cd9c14fa23a81e897a0773f4e45e078c2aa4bd0f24f unknown_commands=0
2026-12-02 09:30:48 UTC  DONE  all conditions hold
2026-12-02 09:46:34 UTC  DONE  all conditions hold
2026-12-02 09:50:04 UTC  DONE  all conditions hold
```
