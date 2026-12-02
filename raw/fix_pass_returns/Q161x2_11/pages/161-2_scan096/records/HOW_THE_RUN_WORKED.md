# How the run worked: Q161x2_11_161-2_096

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x2_11_161-2_096

Page: cote 161-2, scan 96. Written by tools/done.py from out/progress.log, 2026-12-02 08:55:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 16 |
| low | 3 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 11 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:44:05 UTC  PLACES  places=20 pictures=7 his=0 placed_by_map=29
2026-12-02 08:45:51 UTC  CROP  P01 P01_c01.jpg scan_box=758,189,885,266 size=700x424
2026-12-02 08:45:51 UTC  CROP  P02 P02_c01.jpg scan_box=1166,191,1474,260 size=700x157
2026-12-02 08:45:52 UTC  CROP  P04 P04_c01.jpg scan_box=648,390,922,459 size=700x176
2026-12-02 08:45:52 UTC  CROP  P06 P06_c01.jpg scan_box=785,520,854,590 size=690x700
2026-12-02 08:45:52 UTC  CROP  P08 P08_c01.jpg scan_box=258,668,345,759 size=669x700
2026-12-02 08:45:52 UTC  CROP  P09 P09_c01.jpg scan_box=790,675,1293,773 size=700x136
2026-12-02 08:45:52 UTC  CROP  P11 P11_c01.jpg scan_box=547,790,779,867 size=700x232
2026-12-02 08:45:52 UTC  CROP  P13 P13_c01.jpg scan_box=860,935,1298,984 size=700x78
2026-12-02 08:45:53 UTC  CROP  P14 P14_c01.jpg scan_box=1178,1204,1502,1293 size=700x192
2026-12-02 08:45:53 UTC  CROP  P15 P15_c01.jpg scan_box=665,1202,765,1266 size=700x448
2026-12-02 08:45:53 UTC  CROP  P17 P17_c01.jpg scan_box=808,1249,985,1339 size=700x356
2026-12-02 08:45:53 UTC  CROP  P18 P18_c01.jpg scan_box=1278,1267,1524,1334 size=700x191
2026-12-02 08:45:53 UTC  CROP  P20 P20_c01.jpg scan_box=1354,1506,1632,1578 size=700x181
2026-12-02 08:45:54 UTC  CROP  P21 P21_c01.jpg scan_box=716,1562,923,1651 size=700x301
2026-12-02 08:45:54 UTC  CROP  P22 P22_c01.jpg scan_box=1144,1574,1413,1632 size=700x151
2026-12-02 08:45:54 UTC  CROP  P23 P23_c01.jpg scan_box=675,1643,1071,1705 size=700x110
2026-12-02 08:45:54 UTC  CROP  P26 P26_c01.jpg scan_box=909,1850,1048,1901 size=700x257
2026-12-02 08:45:54 UTC  CROP  P28 P28_c01.jpg scan_box=890,1927,1006,1974 size=700x284
2026-12-02 08:47:24 UTC  CROP  P14 P14_c02.jpg scan_box=886,937,1425,1015 size=700x101
2026-12-02 08:47:24 UTC  CROP  X01 X01_c01.jpg scan_box=757,1915,836,1997 size=674x700 on=G07
2026-12-02 08:47:24 UTC  CROP  X02 X02_c01.jpg scan_box=1030,1918,1181,1974 size=700x260 on=G07
2026-12-02 08:48:11 UTC  READINGS  places=20 letters=40 seen_sha256=3f9b21c1a4046ef82b652b1bf211b7978eb271bed81b51b25dc154f51e1ea7db
2026-12-02 08:48:57 UTC  CROP  X01 X01_c02.jpg scan_box=65,836,365,945 size=700x254 on=page.jpg
2026-12-02 08:52:34 UTC  APPLY  places=20 changed=8 page_sha256=af1e4eca645a1ed0d5753ea7c777663660a59143aba5e686e5064ccc05207b23 answers_sha256=33e57dd1f59b92e9d6e09269bcf361bee5f6ea38e08e4616359f008429ec90c5 unknown_commands=0
2026-12-02 08:52:34 UTC  DONE  all conditions hold
2026-12-02 08:54:17 UTC  DONE  all conditions hold
2026-12-02 08:55:46 UTC  DONE  all conditions hold
```
