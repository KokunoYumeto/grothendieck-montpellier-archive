# How the run worked: Q19_04_19_022

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q19_04_19_022

Page: cote 19, scan 22. Written by tools/done.py from out/progress.log, 2026-12-02 09:16:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 31 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

31 places listed.

| by choice | places |
|---|---|
| a letter | 22 |
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SENSE | 3 |
| SKELETON | 8 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 26 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 12 |
| kept, without a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:34:26 UTC  PLACES  places=31 pictures=5 his=0 placed_by_map=33
2026-12-02 08:53:34 UTC  CROP  P01 P01_c01.jpg scan_box=282,52,679,131 size=700x139
2026-12-02 08:53:34 UTC  CROP  P05 P05_c01.jpg scan_box=255,417,424,527 size=700x456
2026-12-02 08:53:35 UTC  CROP  P06 P06_c01.jpg scan_box=766,457,1113,527 size=700x141
2026-12-02 08:53:35 UTC  CROP  P07 P07_c01.jpg scan_box=1268,529,1559,626 size=700x233
2026-12-02 08:53:35 UTC  CROP  P08 P08_c01.jpg scan_box=807,715,942,783 size=700x353
2026-12-02 08:53:35 UTC  CROP  P09 P09_c01.jpg scan_box=324,1230,801,1402 size=700x252
2026-12-02 08:53:35 UTC  CROP  P11 P11_c01.jpg scan_box=988,1290,1164,1377 size=700x346 on=G04
2026-12-02 08:53:35 UTC  CROP  P12 P12_c01.jpg scan_box=1532,1290,1666,1386 size=700x501 on=G04
2026-12-02 08:53:36 UTC  CROP  P13 P13_c01.jpg scan_box=912,1379,1128,1446 size=700x217
2026-12-02 08:53:36 UTC  CROP  P13 P13_c02.jpg scan_box=1245,1375,1425,1447 size=700x280
2026-12-02 08:53:36 UTC  CROP  P14 P14_c01.jpg scan_box=1451,1442,1688,1519 size=700x227
2026-12-02 08:53:36 UTC  CROP  P15 P15_c01.jpg scan_box=743,1518,1011,1597 size=700x206
2026-12-02 08:53:36 UTC  CROP  P16 P16_c01.jpg scan_box=498,1639,685,1708 size=700x258
2026-12-02 08:53:36 UTC  CROP  P18 P18_c01.jpg scan_box=892,1687,1012,1762 size=700x438
2026-12-02 08:53:36 UTC  CROP  P19 P19_c01.jpg scan_box=1082,1674,1245,1752 size=700x335
2026-12-02 08:53:37 UTC  CROP  P20 P20_c01.jpg scan_box=1151,1687,1270,1760 size=700x429
2026-12-02 08:53:37 UTC  CROP  P21 P21_c01.jpg scan_box=1176,1603,1672,1712 size=700x154
2026-12-02 08:53:37 UTC  CROP  P22 P22_c01.jpg scan_box=772,1766,908,1837 size=700x365
2026-12-02 08:53:37 UTC  CROP  P22 P22_c02.jpg scan_box=1041,1767,1202,1840 size=700x317
2026-12-02 08:53:37 UTC  CROP  P25 P25_c01.jpg scan_box=1269,1836,1443,1897 size=700x245
2026-12-02 08:53:37 UTC  CROP  P25 P25_c02.jpg scan_box=1598,1842,1751,1916 size=700x339
2026-12-02 08:53:37 UTC  CROP  P27 P27_c01.jpg scan_box=681,1950,1022,2026 size=700x156
2026-12-02 08:53:38 UTC  CROP  P28 P28_c01.jpg scan_box=1056,1934,1195,2009 size=700x378
2026-12-02 08:53:38 UTC  CROP  P32 P32_c01.jpg scan_box=398,2134,1039,2203 size=700x75
2026-12-02 08:53:38 UTC  CROP  P34 P34_c01.jpg scan_box=31,1474,305,2112 size=301x700 on=page.jpg
2026-12-02 08:53:38 UTC  CROP  P34 P34_c02.jpg scan_box=31,851,309,1510 size=295x700 on=page.jpg
2026-12-02 08:53:38 UTC  CROP  P34 P34_c03.jpg scan_box=31,301,286,915 size=291x700 on=page.jpg
2026-12-02 08:54:38 UTC  READINGS  places=31 letters=60 seen_sha256=6ae9f828df0acc78efd3e053afce2b7718b841c401636ed2c4c9aa481965b2af
2026-12-02 09:01:10 UTC  CROP  P25 P25_c03.jpg scan_box=1597,1855,1752,1981 size=700x569
2026-12-02 09:01:10 UTC  CROP  P11 P11_c02.jpg scan_box=1136,1282,1545,1377 size=700x163 on=G03
2026-12-02 09:01:10 UTC  CROP  X01 X01_c01.jpg scan_box=808,1373,1116,1459 size=700x195 on=G04
2026-12-02 09:01:10 UTC  CROP  P26 P26_c01.jpg scan_box=1335,1899,1625,1967 size=700x164 on=G05
2026-12-02 09:01:10 UTC  CROP  P05 P05_c02.jpg scan_box=1429,394,1747,474 size=700x176
2026-12-02 09:02:25 UTC  CROP  P34 P34_c04.jpg scan_box=11,923,123,1070 size=533x700 on=page.jpg
2026-12-02 09:04:12 UTC  APPLY  places=31 changed=11 page_sha256=19d9680370bfc9f4fa567dd3eb5b300a34a944f73cf9d27f8564a66fb7dc6b56 answers_sha256=a5937bf0ef314dff11991a895466292cd0c3d69aa2d6ab6b842ee66efdcaab46 unknown_commands=0
2026-12-02 09:04:12 UTC  DONE  all conditions hold
2026-12-02 09:16:22 UTC  APPLY  places=31 changed=11 page_sha256=19d9680370bfc9f4fa567dd3eb5b300a34a944f73cf9d27f8564a66fb7dc6b56 answers_sha256=217bc8f119802cc196c2550cc35ddc947d04d031ea27009667074e5627fc0395 unknown_commands=0
2026-12-02 09:16:22 UTC  DONE  all conditions hold
2026-12-02 09:16:50 UTC  DONE  all conditions hold
```
