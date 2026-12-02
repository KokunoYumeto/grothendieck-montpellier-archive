# How the run worked: Q121_08_121_060

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q121_08_121_060

Page: cote 121, scan 60. Written by tools/done.py from out/progress.log, 2026-12-02 09:03:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 6 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 16 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:27:51 UTC  PLACES  places=19 pictures=5 his=0 placed_by_map=21
2026-12-02 08:29:04 UTC  CROP  P01 P01_c01.jpg scan_box=370,173,481,243 size=700x441
2026-12-02 08:29:04 UTC  CROP  P02 P02_c01.jpg scan_box=732,242,990,303 size=700x166
2026-12-02 08:29:04 UTC  CROP  P03 P03_c01.jpg scan_box=1223,310,1629,389 size=700x136
2026-12-02 08:29:04 UTC  CROP  P04 P04_c01.jpg scan_box=258,486,442,575 size=700x339
2026-12-02 08:29:04 UTC  CROP  P06 P06_c01.jpg scan_box=856,494,1369,566 size=700x98
2026-12-02 08:29:05 UTC  CROP  P07 P07_c01.jpg scan_box=1129,552,1308,639 size=700x340
2026-12-02 08:29:05 UTC  CROP  P08 P08_c01.jpg scan_box=266,646,476,725 size=700x263
2026-12-02 08:29:05 UTC  CROP  P09 P09_c01.jpg scan_box=1135,689,1323,782 size=700x346
2026-12-02 08:29:05 UTC  CROP  P10 P10_c01.jpg scan_box=804,772,992,865 size=700x346
2026-12-02 08:29:05 UTC  CROP  P11 P11_c01.jpg scan_box=649,888,783,955 size=700x350
2026-12-02 08:29:05 UTC  CROP  P12 P12_c01.jpg scan_box=1246,961,1521,1021 size=700x153
2026-12-02 08:29:05 UTC  CROP  P13 P13_c01.jpg scan_box=779,1330,1394,1450 size=700x137
2026-12-02 08:29:06 UTC  CROP  P14 P14_c01.jpg scan_box=694,1434,975,1569 size=700x336
2026-12-02 08:29:06 UTC  CROP  P15 P15_c01.jpg scan_box=1126,1547,1311,1639 size=700x348
2026-12-02 08:29:06 UTC  CROP  P17 P17_c01.jpg scan_box=1145,1728,1325,1815 size=700x338
2026-12-02 08:29:06 UTC  CROP  P18 P18_c01.jpg scan_box=1349,1719,1585,1805 size=700x255
2026-12-02 08:29:06 UTC  CROP  P19 P19_c01.jpg scan_box=463,1835,830,1923 size=700x168
2026-12-02 08:29:06 UTC  CROP  P20 P20_c01.jpg scan_box=1070,1817,1436,1934 size=700x224
2026-12-02 08:29:06 UTC  CROP  P21 P21_c01.jpg scan_box=262,2060,470,2325 size=549x700
2026-12-02 08:29:07 UTC  CROP  P21 P21_c02.jpg scan_box=438,2240,894,2324 size=700x129
2026-12-02 08:30:04 UTC  READINGS  places=19 letters=38 seen_sha256=e3577333174f1c7e27a5a3e59e8ca3618df52b73b662d83cce507e58798eb7e0
2026-12-02 08:31:38 UTC  CROP  X01 X01_c01.jpg scan_box=983,1008,1275,1091 size=700x199 on=G03
2026-12-02 08:31:38 UTC  CROP  X02 X02_c01.jpg scan_box=1090,1188,1337,1282 size=700x266 on=G04
2026-12-02 08:31:38 UTC  CROP  X03 X03_c01.jpg scan_box=809,1340,1196,1455 size=700x208 on=G04
2026-12-02 08:31:38 UTC  CROP  X04 X04_c01.jpg scan_box=1009,1645,1553,1749 size=700x134 on=G04
2026-12-02 08:34:33 UTC  APPLY  places=19 changed=11 page_sha256=eca133ced50bfaf8b108983684040960082ddc7bcc66d0fccbe7f7c294b91f0d answers_sha256=d61c744faf1518b67599434f4beb4909a314794264ffb5f77ccbd1ea38b451b4 unknown_commands=0
2026-12-02 08:34:33 UTC  DONE  all conditions hold
2026-12-02 09:03:14 UTC  DONE  all conditions hold
```
