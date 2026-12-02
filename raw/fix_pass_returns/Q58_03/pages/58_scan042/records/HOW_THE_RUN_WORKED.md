# How the run worked: Q58_03_58_042

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q58_03_58_042

Page: cote 58, scan 42. Written by tools/done.py from out/progress.log, 2026-12-02 12:14:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 10 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 5 |
| SKELETON | 2 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 11 |
| low | 2 |
| medium | 7 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:39:39 UTC  PLACES  places=20 pictures=6 his=0 placed_by_map=29
2026-12-02 11:40:38 UTC  CROP  P01 P01_c01.jpg scan_box=625,53,915,155 size=700x246
2026-12-02 11:40:39 UTC  CROP  P01 P01_c02.jpg scan_box=979,80,1191,167 size=700x287
2026-12-02 11:40:39 UTC  CROP  P02 P02_c01.jpg scan_box=248,472,401,595 size=700x563 on=page.jpg
2026-12-02 11:40:39 UTC  CROP  P03 P03_c01.jpg scan_box=982,406,1324,492 size=700x176
2026-12-02 11:40:39 UTC  CROP  P04 P04_c01.jpg scan_box=1410,336,1662,474 size=700x383
2026-12-02 11:40:39 UTC  CROP  P06 P06_c01.jpg scan_box=763,589,1022,654 size=700x176
2026-12-02 11:40:39 UTC  CROP  P09 P09_c01.jpg scan_box=589,789,659,865 size=645x700
2026-12-02 11:40:40 UTC  CROP  P10 P10_c01.jpg scan_box=818,730,1304,807 size=700x111
2026-12-02 11:40:40 UTC  CROP  P11 P11_c01.jpg scan_box=379,892,467,980 size=700x700
2026-12-02 11:40:40 UTC  CROP  P11 P11_c02.jpg scan_box=1013,888,1374,986 size=700x190
2026-12-02 11:40:40 UTC  CROP  P12 P12_c01.jpg scan_box=380,1010,980,1083 size=700x85
2026-12-02 11:40:40 UTC  CROP  P14 P14_c01.jpg scan_box=305,1239,443,1316 size=700x391 on=page.jpg
2026-12-02 11:40:41 UTC  CROP  P15 P15_c01.jpg scan_box=403,1474,478,1544 size=700x653
2026-12-02 11:40:41 UTC  CROP  P17 P17_c01.jpg scan_box=413,1561,617,1632 size=700x244
2026-12-02 11:40:41 UTC  CROP  P18 P18_c01.jpg scan_box=500,1647,845,1707 size=700x122
2026-12-02 11:40:41 UTC  CROP  P21 P21_c01.jpg scan_box=1508,1690,1605,1759 size=700x498
2026-12-02 11:40:41 UTC  CROP  P22 P22_c01.jpg scan_box=1370,1767,1500,1866 size=700x533
2026-12-02 11:40:41 UTC  CROP  P24 P24_c01.jpg scan_box=887,1818,1382,1898 size=700x113
2026-12-02 11:40:42 UTC  CROP  P25 P25_c01.jpg scan_box=1206,1931,1353,2007 size=700x362
2026-12-02 11:40:42 UTC  CROP  P26 P26_c01.jpg scan_box=434,2062,506,2124 size=700x603
2026-12-02 11:40:42 UTC  CROP  P27 P27_c01.jpg scan_box=930,2024,1018,2091 size=700x533
2026-12-02 11:40:42 UTC  CROP  P30 P30_c01.jpg scan_box=40,1598,390,1975 size=650x700
2026-12-02 11:40:42 UTC  CROP  P30 P30_c02.jpg scan_box=15,1712,428,2056 size=700x583 on=page.jpg
2026-12-02 11:42:17 UTC  READINGS  places=20 letters=39 seen_sha256=5cd02bcbf091a309db9efe308d5751ccb08d5ed3e5528714da6781fdba30dcdd
2026-12-02 11:44:31 UTC  CROP  X01 X01_c01.jpg scan_box=879,1623,1121,1692 size=700x200 on=G05
2026-12-02 11:46:42 UTC  APPLY  places=20 changed=17 page_sha256=c79d0722ff6d4849b20af664de3485e75aae2303e3f191ec271697d663cfdb78 answers_sha256=3eeb7afba2f9a0d8616721ce959f0668f3eed04219fabf1babdb205b4e0d10c5 unknown_commands=0
2026-12-02 11:46:42 UTC  DONE  all conditions hold
2026-12-02 12:14:44 UTC  DONE  all conditions hold
```
