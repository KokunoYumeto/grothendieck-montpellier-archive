# How the run worked: Q115_02_115_004

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q115_02_115_004

Page: cote 115, scan 4. Written by tools/done.py from out/progress.log, 2026-12-02 09:44:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 28 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 36 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

28 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 9 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 20 |

| confidence | places |
|---|---|
| high | 20 |
| medium | 8 |

Flags (out/flags.tsv): 6.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 15 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:10:20 UTC  PLACES  places=28 pictures=7 his=0 placed_by_map=32
2026-12-02 09:12:20 UTC  CROP  P01 P01_c01.jpg scan_box=181,449,617,754 size=700x490
2026-12-02 09:12:20 UTC  CROP  P01 P01_c02.jpg scan_box=639,334,955,571 size=700x525
2026-12-02 09:12:20 UTC  CROP  P02 P02_c01.jpg scan_box=108,808,492,1144 size=700x612 on=G02
2026-12-02 09:12:20 UTC  CROP  P03 P03_c01.jpg scan_box=586,842,1271,1047 size=700x209 on=G03
2026-12-02 09:12:20 UTC  CROP  P03 P03_c02.jpg scan_box=597,1048,1246,1157 size=700x118 on=G03
2026-12-02 09:12:20 UTC  CROP  P04 P04_c01.jpg scan_box=577,1171,1298,1363 size=700x186
2026-12-02 09:12:21 UTC  CROP  P04 P04_c02.jpg scan_box=1219,1348,1989,1484 size=700x124
2026-12-02 09:12:21 UTC  CROP  P06 P06_c01.jpg scan_box=808,1551,1451,1650 size=700x108
2026-12-02 09:12:21 UTC  CROP  P06 P06_c02.jpg scan_box=1518,1550,2195,1651 size=700x104
2026-12-02 09:12:21 UTC  CROP  P09 P09_c01.jpg scan_box=1003,1632,1683,1708 size=700x78
2026-12-02 09:12:21 UTC  CROP  P10 P10_c01.jpg scan_box=1716,1637,2096,1715 size=700x144
2026-12-02 09:12:22 UTC  CROP  P11 P11_c01.jpg scan_box=176,1713,461,1785 size=700x177
2026-12-02 09:12:22 UTC  CROP  P12 P12_c01.jpg scan_box=765,1704,987,1771 size=700x211
2026-12-02 09:12:22 UTC  CROP  P13 P13_c01.jpg scan_box=1026,1700,1527,1775 size=700x105
2026-12-02 09:12:22 UTC  CROP  P14 P14_c01.jpg scan_box=1823,1713,2191,1765 size=700x99
2026-12-02 09:12:22 UTC  CROP  P15 P15_c01.jpg scan_box=115,1751,652,1829 size=700x102
2026-12-02 09:12:22 UTC  CROP  P16 P16_c01.jpg scan_box=631,1766,742,1845 size=700x498
2026-12-02 09:12:22 UTC  CROP  P17 P17_c01.jpg scan_box=1303,1754,2000,1857 size=700x103
2026-12-02 09:12:23 UTC  CROP  P19 P19_c01.jpg scan_box=580,1929,1073,2003 size=700x105
2026-12-02 09:12:23 UTC  CROP  P20 P20_c01.jpg scan_box=1093,1919,1548,2018 size=700x152
2026-12-02 09:12:23 UTC  CROP  P21 P21_c01.jpg scan_box=1337,1994,1942,2115 size=700x140
2026-12-02 09:12:23 UTC  CROP  P22 P22_c01.jpg scan_box=612,2096,849,2156 size=700x177
2026-12-02 09:12:23 UTC  CROP  P24 P24_c01.jpg scan_box=2047,2096,2218,2159 size=700x258
2026-12-02 09:12:23 UTC  CROP  P25 P25_c01.jpg scan_box=756,2145,1097,2265 size=700x246
2026-12-02 09:12:24 UTC  CROP  P25 P25_c02.jpg scan_box=1536,2149,2058,2256 size=700x143
2026-12-02 09:12:24 UTC  CROP  P26 P26_c01.jpg scan_box=705,2261,1152,2358 size=700x152
2026-12-02 09:12:24 UTC  CROP  P26 P26_c02.jpg scan_box=1178,2258,1828,2356 size=700x106
2026-12-02 09:12:24 UTC  CROP  P27 P27_c01.jpg scan_box=642,2360,1194,2499 size=700x176
2026-12-02 09:12:24 UTC  CROP  P27 P27_c02.jpg scan_box=1262,2349,1702,2529 size=700x286
2026-12-02 09:12:24 UTC  CROP  P28 P28_c01.jpg scan_box=1110,2524,1363,2615 size=700x252
2026-12-02 09:12:25 UTC  CROP  P29 P29_c01.jpg scan_box=1614,2538,2131,2608 size=700x95
2026-12-02 09:12:25 UTC  CROP  P31 P31_c01.jpg scan_box=1792,2649,2180,2762 size=700x204
2026-12-02 09:12:25 UTC  CROP  P32 P32_c01.jpg scan_box=660,2741,740,2821 size=700x700
2026-12-02 09:12:25 UTC  CROP  P33 P33_c01.jpg scan_box=63,74,936,206 size=700x106 on=G01
2026-12-02 09:12:25 UTC  CROP  P33 P33_c02.jpg scan_box=112,203,848,371 size=700x160 on=G01
2026-12-02 09:12:26 UTC  CROP  P33 P33_c03.jpg scan_box=26,395,347,765 size=607x700 on=G01
2026-12-02 09:14:08 UTC  READINGS  places=28 letters=55 seen_sha256=18fd27d9c678fc311523fce98689e47fbac054986541825f0b0ff5d1982efbca
2026-12-02 09:15:29 UTC  CROP  P15 P15_c02.jpg scan_box=1994,1670,2219,1755 size=700x264
2026-12-02 09:15:29 UTC  CROP  P17 P17_c02.jpg scan_box=1522,1751,1673,1830 size=700x366
2026-12-02 09:15:30 UTC  CROP  P20 P20_c02.jpg scan_box=1557,1921,2100,2008 size=700x112
2026-12-02 09:15:30 UTC  CROP  P29 P29_c02.jpg scan_box=1388,2519,1699,2613 size=700x212 on=G06
2026-12-02 09:15:30 UTC  CROP  P33 P33_c04.jpg scan_box=63,674,211,759 size=700x402 on=G01
2026-12-02 09:15:30 UTC  CROP  X01 X01_c01.jpg scan_box=1730,2581,1876,2662 size=700x388 on=G07
2026-12-02 09:18:43 UTC  APPLY  places=28 changed=12 page_sha256=638b434c58d0b3d93421100e6f0813e64bb2a860991b4d6c6b4071bb2e51a3c0 answers_sha256=9066c7700d07bef4a65b7e9993d2d5a0d7c9aced789b0bffdd097b90f41d2c24 unknown_commands=2
2026-12-02 09:18:43 UTC  DONE  all conditions hold
2026-12-02 09:19:23 UTC  APPLY  places=28 changed=12 page_sha256=e0028d6705a380e6fea263ae414d17489e01c216394fd784c2ae1ee125e66c92 answers_sha256=bd9842531a673d7bb790ad091245272b16e9f3c313c30ae8d18f77cb423b8672 unknown_commands=0
2026-12-02 09:19:23 UTC  DONE  all conditions hold
2026-12-02 09:38:13 UTC  APPLY  places=28 changed=12 page_sha256=9b838d479a05d3fea7e947fead2172b2aa59be344b917656fbc257d444097bc6 answers_sha256=8bb802cc390f3a3a501682b09ac3fc70d35b50bdf83d5990dee4ac9dbdc2b244 unknown_commands=0
2026-12-02 09:38:13 UTC  DONE  all conditions hold
2026-12-02 09:44:57 UTC  DONE  all conditions hold
```
