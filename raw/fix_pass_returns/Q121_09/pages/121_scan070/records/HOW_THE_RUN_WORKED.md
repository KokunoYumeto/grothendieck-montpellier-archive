# How the run worked: Q121_09_121_070

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q121_09_121_070

Page: cote 121, scan 70. Written by tools/done.py from out/progress.log, 2026-12-02 09:12:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 31 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 34 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

31 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 10 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 13 |
| PAGE | 3 |
| SKELETON | 2 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 21 |
| low | 6 |
| medium | 4 |

Flags (out/flags.tsv): 5.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 16 |
| kept, on a close-up | 16 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:54:03 UTC  PLACES  places=31 pictures=6 his=0 placed_by_map=63
2026-12-02 08:56:53 UTC  CROP  P02 P02_c01.jpg scan_box=1256,82,1489,169 size=700x261 on=G01
2026-12-02 08:56:53 UTC  CROP  P04 P04_c01.jpg scan_box=803,143,1049,221 size=700x222 on=G01
2026-12-02 08:56:53 UTC  CROP  P05 P05_c01.jpg scan_box=236,239,305,306 size=700x680 on=G01
2026-12-02 08:56:53 UTC  CROP  P08 P08_c01.jpg scan_box=234,321,308,399 size=664x700 on=G01
2026-12-02 08:56:53 UTC  CROP  P12 P12_c01.jpg scan_box=225,501,300,583 size=640x700 on=G02
2026-12-02 08:56:53 UTC  CROP  P15 P15_c01.jpg scan_box=1358,460,1673,563 size=700x229 on=G02
2026-12-02 08:56:53 UTC  CROP  P16 P16_c01.jpg scan_box=1168,579,1673,686 size=700x148 on=G02
2026-12-02 08:56:54 UTC  CROP  P17 P17_c01.jpg scan_box=238,579,1010,661 size=700x74 on=G03
2026-12-02 08:56:54 UTC  CROP  P20 P20_c01.jpg scan_box=220,727,318,808 size=700x579 on=G03
2026-12-02 08:56:54 UTC  CROP  P24 P24_c01.jpg scan_box=691,801,785,862 size=700x454 on=G03
2026-12-02 08:56:54 UTC  CROP  P25 P25_c01.jpg scan_box=565,876,670,959 size=700x553 on=G03
2026-12-02 08:56:54 UTC  CROP  P31 P31_c01.jpg scan_box=1391,1121,1682,1200 size=700x190 on=G04
2026-12-02 08:56:54 UTC  CROP  P35 P35_c01.jpg scan_box=828,1245,1056,1336 size=700x279 on=G04
2026-12-02 08:56:54 UTC  CROP  P36 P36_c01.jpg scan_box=271,1354,848,1442 size=700x107 on=G04
2026-12-02 08:56:55 UTC  CROP  P38 P38_c01.jpg scan_box=866,1457,1242,1547 size=700x168 on=G05
2026-12-02 08:56:55 UTC  CROP  P39 P39_c01.jpg scan_box=1260,1416,1665,1569 size=700x264 on=G05
2026-12-02 08:56:55 UTC  CROP  P43 P43_c01.jpg scan_box=1113,1584,1215,1652 size=700x467 on=G05
2026-12-02 08:56:55 UTC  CROP  P44 P44_c01.jpg scan_box=1080,1653,1189,1722 size=700x443 on=G05
2026-12-02 08:56:55 UTC  CROP  P45 P45_c01.jpg scan_box=1514,1656,1667,1736 size=700x366 on=G05
2026-12-02 08:56:55 UTC  CROP  P46 P46_c01.jpg scan_box=501,1742,644,1818 size=700x372 on=G05
2026-12-02 08:56:55 UTC  CROP  P47 P47_c01.jpg scan_box=769,1737,905,1816 size=700x407 on=G05
2026-12-02 08:56:56 UTC  CROP  P48 P48_c01.jpg scan_box=920,1744,1051,1818 size=700x395 on=G05
2026-12-02 08:56:56 UTC  CROP  P49 P49_c01.jpg scan_box=244,1811,418,1897 size=700x346 on=G06
2026-12-02 08:56:56 UTC  CROP  P51 P51_c01.jpg scan_box=1528,1777,1663,1879 size=700x529 on=G05
2026-12-02 08:56:56 UTC  CROP  P55 P55_c01.jpg scan_box=881,1950,989,2034 size=700x544 on=G06
2026-12-02 08:56:56 UTC  CROP  P56 P56_c01.jpg scan_box=985,1949,1661,2029 size=700x83 on=G06
2026-12-02 08:56:56 UTC  CROP  P57 P57_c01.jpg scan_box=728,2040,1067,2118 size=700x161 on=G06
2026-12-02 08:56:57 UTC  CROP  P58 P58_c01.jpg scan_box=539,2157,653,2245 size=700x540 on=G06
2026-12-02 08:56:57 UTC  CROP  P60 P60_c01.jpg scan_box=1277,2128,1354,2197 size=700x627 on=G06
2026-12-02 08:56:57 UTC  CROP  P65 P65_c01.jpg scan_box=0,1226,176,1894 size=184x700 on=page.jpg
2026-12-02 08:56:57 UTC  CROP  P65 P65_c02.jpg scan_box=0,607,192,1255 size=207x700 on=page.jpg
2026-12-02 08:56:57 UTC  CROP  P66 P66_c01.jpg scan_box=4,1746,561,2342 size=654x700 on=page.jpg
2026-12-02 08:58:39 UTC  CROP  P45 P45_c02.jpg scan_box=1539,1626,1670,1707 size=700x433 on=G05
2026-12-02 08:58:39 UTC  CROP  P55 P55_c02.jpg scan_box=1161,1950,1273,2029 size=700x494 on=G06
2026-12-02 08:59:55 UTC  READINGS  places=31 letters=60 seen_sha256=cd7849028c9779ba3e32c457ccb753dd96a39c0d48bf4c5f78dca5f4de09c165
2026-12-02 09:01:45 UTC  CROP  P49 P49_c02.jpg scan_box=269,1850,648,1899 size=700x91 on=G06
2026-12-02 09:01:45 UTC  CROP  P65 P65_c03.jpg scan_box=28,1834,384,2182 size=700x684 on=page.jpg
2026-12-02 09:01:45 UTC  CROP  P66 P66_c02.jpg scan_box=40,1634,172,1918 size=325x700 on=page.jpg
2026-12-02 09:01:46 UTC  CROP  X01 X01_c01.jpg scan_box=1193,1042,1340,1117 size=700x357 on=G04
2026-12-02 09:03:39 UTC  CROP  P33 P33_c01.jpg scan_box=835,1199,1101,1262 size=700x166 on=G04
2026-12-02 09:09:14 UTC  APPLY  places=31 changed=16 page_sha256=8524391e086cb49f0505d908b3538813a73f4bd42f44fc222a6768a206e5acd7 answers_sha256=048fe0b589fa93d11c1c2e30fd322360a25c254aa5879506249a0c61599e50b4 unknown_commands=0
2026-12-02 09:09:14 UTC  DONE  all conditions hold
2026-12-02 09:12:02 UTC  READINGS  places=31 letters=60 seen_sha256=4abcd673a24d879295ca85d7beb7a008d8ebca869459400d884709b1473ed585
2026-12-02 09:12:02 UTC  APPLY  places=31 changed=16 page_sha256=8524391e086cb49f0505d908b3538813a73f4bd42f44fc222a6768a206e5acd7 answers_sha256=1f4e9d749aba27acbbbd101f13101df65418d571506a1dd0240a207c99d4ee0d unknown_commands=0
2026-12-02 09:12:02 UTC  DONE  all conditions hold
2026-12-02 09:12:46 UTC  DONE  all conditions hold
```
