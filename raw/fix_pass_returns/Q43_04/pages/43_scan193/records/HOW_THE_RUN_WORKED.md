# How the run worked: Q43_04_43_193

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q43_04_43_193

Page: cote 43, scan 193. Written by tools/done.py from out/progress.log, 2026-12-02 09:30:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 28 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 32 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

28 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 8 |
| open | 13 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 10 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 16 |
| low | 3 |
| medium | 9 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 18 |
| kept, on a close-up | 11 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:13:39 UTC  PLACES  places=28 pictures=6 his=0 placed_by_map=24
2026-12-02 09:16:20 UTC  CROP  P02 P02_c01.jpg scan_box=308,184,731,297 size=700x187
2026-12-02 09:16:20 UTC  CROP  P03 P03_c01.jpg scan_box=1238,400,1452,486 size=700x281
2026-12-02 09:16:21 UTC  CROP  P04 P04_c01.jpg scan_box=355,690,642,783 size=700x227 on=G02
2026-12-02 09:16:21 UTC  CROP  P05 P05_c01.jpg scan_box=414,787,761,874 size=700x176 on=G02
2026-12-02 09:16:21 UTC  CROP  P06 P06_c01.jpg scan_box=945,798,1191,868 size=700x199
2026-12-02 09:16:21 UTC  CROP  P07 P07_c01.jpg scan_box=975,858,1166,916 size=700x213 on=G03
2026-12-02 09:16:21 UTC  CROP  P08 P08_c01.jpg scan_box=1133,905,1516,1007 size=700x186 on=G03
2026-12-02 09:16:21 UTC  CROP  P08 P08_c02.jpg scan_box=335,1034,553,1110 size=700x244 on=G03
2026-12-02 09:16:22 UTC  CROP  P09 P09_c01.jpg scan_box=846,1035,1180,1108 size=700x153 on=G03
2026-12-02 09:16:22 UTC  CROP  P10 P10_c01.jpg scan_box=1069,1138,1326,1233 size=700x259
2026-12-02 09:16:22 UTC  CROP  P11 P11_c01.jpg scan_box=1156,1243,1611,1331 size=700x135
2026-12-02 09:16:22 UTC  CROP  P13 P13_c01.jpg scan_box=657,1457,1289,1557 size=700x111 on=G04
2026-12-02 09:16:22 UTC  CROP  P14 P14_c01.jpg scan_box=1276,1478,1476,1534 size=700x196 on=G04
2026-12-02 09:16:22 UTC  CROP  P15 P15_c01.jpg scan_box=377,1559,587,1633 size=700x247 on=G05
2026-12-02 09:16:22 UTC  CROP  P16 P16_c01.jpg scan_box=616,1554,879,1635 size=700x216 on=G05
2026-12-02 09:16:23 UTC  CROP  P17 P17_c01.jpg scan_box=925,1559,1124,1652 size=700x327 on=G05
2026-12-02 09:16:23 UTC  CROP  P18 P18_c01.jpg scan_box=1180,1552,1520,1641 size=700x183 on=G05
2026-12-02 09:16:23 UTC  CROP  P18 P18_c02.jpg scan_box=369,1647,630,1707 size=700x161 on=G05
2026-12-02 09:16:23 UTC  CROP  P19 P19_c01.jpg scan_box=658,1644,1048,1715 size=700x127 on=G05
2026-12-02 09:16:23 UTC  CROP  P20 P20_c01.jpg scan_box=1261,1644,1549,1712 size=700x165 on=G05
2026-12-02 09:16:23 UTC  CROP  P21 P21_c01.jpg scan_box=395,1722,728,1797 size=700x158 on=G05
2026-12-02 09:16:24 UTC  CROP  P22 P22_c01.jpg scan_box=1104,1714,1554,1796 size=700x128 on=G05
2026-12-02 09:16:24 UTC  CROP  P23 P23_c01.jpg scan_box=400,1802,853,1885 size=700x128 on=G05
2026-12-02 09:16:24 UTC  CROP  P24 P24_c01.jpg scan_box=341,1879,823,2151 size=700x395
2026-12-02 09:16:24 UTC  CROP  P24 P24_c02.jpg scan_box=775,1868,1344,2151 size=700x348
2026-12-02 09:16:24 UTC  CROP  P24 P24_c03.jpg scan_box=1315,1782,1677,2149 size=690x700
2026-12-02 09:16:24 UTC  CROP  P25 P25_c01.jpg scan_box=1367,215,1671,359 size=700x332 on=G01
2026-12-02 09:16:25 UTC  CROP  P26 P26_c01.jpg scan_box=21,203,511,723 size=660x700 on=G01
2026-12-02 09:16:25 UTC  CROP  P26 P26_c02.jpg scan_box=21,407,434,752 size=700x585 on=G02
2026-12-02 09:16:25 UTC  CROP  P27 P27_c01.jpg scan_box=21,682,395,932 size=700x468 on=G02
2026-12-02 09:16:25 UTC  CROP  P28 P28_c01.jpg scan_box=29,1237,501,1762 size=629x700
2026-12-02 09:16:25 UTC  CROP  P29 P29_c01.jpg scan_box=29,1776,402,2129 size=700x662
2026-12-02 09:18:58 UTC  READINGS  places=28 letters=52 seen_sha256=26c211f7348ae539a5d08310daf4c30c60da1525287d1965e214c73c9dba53b0
2026-12-02 09:20:54 UTC  CROP  X01 X01_c01.jpg scan_box=1312,415,1428,481 size=700x398 on=G01
2026-12-02 09:20:54 UTC  CROP  X02 X02_c01.jpg scan_box=753,568,861,639 size=700x460 on=G02
2026-12-02 09:23:00 UTC  CROP  X03 X03_c01.jpg scan_box=1172,312,1347,389 size=700x308 on=G01
2026-12-02 09:28:47 UTC  APPLY  places=28 changed=18 page_sha256=72203b2a60f6726b9443f4ef884f01b1f380017fd544f7c755709f4294d1f764 answers_sha256=6eac443359010506d4b1a3ab80a3084c5a0808faf8ba86f636968568b318462c unknown_commands=0
2026-12-02 09:28:47 UTC  DONE  all conditions hold
2026-12-02 09:30:47 UTC  DONE  all conditions hold
```
