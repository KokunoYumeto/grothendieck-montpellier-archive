# How the run worked: Q131_01_131_004

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q131_01_131_004

Page: cote 131, scan 4. Written by tools/done.py from out/progress.log, 2026-12-02 09:05:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 31 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 31 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

31 places listed.

| by choice | places |
|---|---|
| a letter | 23 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| PLAIN | 1 |
| SKELETON | 5 |
| STROKE | 18 |

| confidence | places |
|---|---|
| high | 25 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 25 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:20:26 UTC  PLACES  places=31 pictures=5 his=0 placed_by_map=36
2026-12-02 08:22:15 UTC  CROP  P01 P01_c01.jpg scan_box=1068,76,1140,144 size=700x661
2026-12-02 08:22:16 UTC  CROP  P02 P02_c01.jpg scan_box=1204,78,1273,147 size=700x700
2026-12-02 08:22:16 UTC  CROP  P03 P03_c01.jpg scan_box=1308,167,1371,237 size=630x700
2026-12-02 08:22:16 UTC  CROP  P04 P04_c01.jpg scan_box=1365,167,1421,236 size=568x700
2026-12-02 08:22:16 UTC  CROP  P05 P05_c01.jpg scan_box=1419,173,1488,241 size=700x690
2026-12-02 08:22:16 UTC  CROP  P06 P06_c01.jpg scan_box=831,228,1007,308 size=700x318
2026-12-02 08:22:16 UTC  CROP  P08 P08_c01.jpg scan_box=838,458,922,533 size=700x625
2026-12-02 08:22:17 UTC  CROP  P09 P09_c01.jpg scan_box=1241,458,1504,527 size=700x184
2026-12-02 08:22:17 UTC  CROP  P10 P10_c01.jpg scan_box=783,701,1028,774 size=700x209
2026-12-02 08:22:17 UTC  CROP  P11 P11_c01.jpg scan_box=562,782,665,909 size=568x700
2026-12-02 08:22:17 UTC  CROP  P12 P12_c01.jpg scan_box=654,771,772,899 size=645x700
2026-12-02 08:22:17 UTC  CROP  P13 P13_c01.jpg scan_box=649,888,763,969 size=700x497
2026-12-02 08:22:17 UTC  CROP  P14 P14_c01.jpg scan_box=768,884,873,973 size=700x593
2026-12-02 08:22:18 UTC  CROP  P15 P15_c01.jpg scan_box=865,851,999,973 size=700x637
2026-12-02 08:22:18 UTC  CROP  P16 P16_c01.jpg scan_box=1328,844,1500,931 size=700x354
2026-12-02 08:22:41 UTC  CROP  P18 P18_c01.jpg scan_box=477,1084,543,1160 size=608x700
2026-12-02 08:22:41 UTC  CROP  P19 P19_c01.jpg scan_box=596,1081,665,1159 size=619x700
2026-12-02 08:22:41 UTC  CROP  P20 P20_c01.jpg scan_box=811,1170,1185,1265 size=700x178
2026-12-02 08:22:41 UTC  CROP  P21 P21_c01.jpg scan_box=623,1301,755,1368 size=700x355
2026-12-02 08:22:41 UTC  CROP  P22 P22_c01.jpg scan_box=897,1355,973,1444 size=598x700
2026-12-02 08:22:41 UTC  CROP  P23 P23_c01.jpg scan_box=985,1347,1069,1444 size=606x700
2026-12-02 08:22:41 UTC  CROP  P25 P25_c01.jpg scan_box=1155,1400,1455,1494 size=700x219
2026-12-02 08:22:42 UTC  CROP  P26 P26_c01.jpg scan_box=613,1527,716,1628 size=700x686
2026-12-02 08:22:42 UTC  CROP  P27 P27_c01.jpg scan_box=710,1517,825,1625 size=700x657
2026-12-02 08:22:42 UTC  CROP  P29 P29_c01.jpg scan_box=1043,1566,1505,1644 size=700x118
2026-12-02 08:22:42 UTC  CROP  P31 P31_c01.jpg scan_box=915,1713,1166,1791 size=700x218
2026-12-02 08:22:42 UTC  CROP  P32 P32_c01.jpg scan_box=1386,1677,1497,1795 size=658x700
2026-12-02 08:22:42 UTC  CROP  P34 P34_c01.jpg scan_box=424,1986,671,2067 size=700x230
2026-12-02 08:22:43 UTC  CROP  P34 P34_c02.jpg scan_box=565,1939,854,2062 size=700x298
2026-12-02 08:22:43 UTC  CROP  P35 P35_c01.jpg scan_box=816,2046,1118,2118 size=700x167
2026-12-02 08:22:43 UTC  CROP  P37 P37_c01.jpg scan_box=46,1399,353,1682 size=700x645
2026-12-02 08:23:47 UTC  READINGS  places=31 letters=62 seen_sha256=438c092ae5069f01b31df2cd1da4e38c1c9e67f99ab179d112b506af14c3c874
2026-12-02 08:24:50 UTC  CROP  P07 P07_c01.jpg scan_box=1371,376,1642,459 size=700x214
2026-12-02 08:24:50 UTC  CROP  P22 P22_c02.jpg scan_box=919,1372,1036,1425 size=700x317
2026-12-02 08:24:50 UTC  CROP  P29 P29_c02.jpg scan_box=1205,1627,1528,1691 size=700x139
2026-12-02 08:26:23 UTC  CROP  X01 X01_c01.jpg scan_box=914,1357,1045,1431 size=700x395 on=G03
2026-12-02 08:28:29 UTC  APPLY  places=31 changed=7 page_sha256=9782acd50bc7c001d7ad7f44d22b1f2f2989d76cb12f29c5b3347991e025db3d answers_sha256=5e1b7a45e338c2cb29481887d0dd040087992c7673d948a6acf300b3448f2ba9 unknown_commands=0
2026-12-02 08:28:29 UTC  DONE  all conditions hold
2026-12-02 09:00:18 UTC  APPLY  places=31 changed=7 page_sha256=9782acd50bc7c001d7ad7f44d22b1f2f2989d76cb12f29c5b3347991e025db3d answers_sha256=5795fd19f0a8fa16d2231c507d77e58321cd94486cdc74c61ba14042facf8091 unknown_commands=0
2026-12-02 09:00:18 UTC  DONE  all conditions hold
2026-12-02 09:05:01 UTC  DONE  all conditions hold
```
