# How the run worked: Q142s_10_142_073

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q142s_10_142_073

Page: cote 142, scan 73. Written by tools/done.py from out/progress.log, 2026-12-02 15:46:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 12 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SENSE | 3 |
| SKELETON | 3 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 11 |
| low | 3 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 16 |
| kept, on a close-up | 6 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:38:19 UTC  PLACES  places=21 pictures=5 his=0 placed_by_map=23
2026-12-02 15:39:52 UTC  CROP  P01 P01_c01.jpg scan_box=1213,260,1485,345 size=700x219
2026-12-02 15:39:52 UTC  CROP  P02 P02_c01.jpg scan_box=262,460,343,522 size=700x536
2026-12-02 15:39:52 UTC  CROP  P05 P05_c01.jpg scan_box=754,591,1173,671 size=700x134
2026-12-02 15:39:52 UTC  CROP  P05 P05_c02.jpg scan_box=301,635,765,714 size=700x119
2026-12-02 15:39:52 UTC  CROP  P06 P06_c01.jpg scan_box=516,717,1097,806 size=700x107
2026-12-02 15:39:53 UTC  CROP  P07 P07_c01.jpg scan_box=565,919,1082,1015 size=700x130
2026-12-02 15:39:53 UTC  CROP  P09 P09_c01.jpg scan_box=1115,971,1335,1066 size=700x302
2026-12-02 15:39:53 UTC  CROP  P10 P10_c01.jpg scan_box=1440,991,1569,1057 size=700x358
2026-12-02 15:39:53 UTC  CROP  P11 P11_c01.jpg scan_box=526,1166,627,1224 size=700x402
2026-12-02 15:39:53 UTC  CROP  P13 P13_c01.jpg scan_box=1105,1065,1242,1156 size=700x465
2026-12-02 15:39:54 UTC  CROP  P14 P14_c01.jpg scan_box=817,1286,1135,1370 size=700x185
2026-12-02 15:39:54 UTC  CROP  P15 P15_c01.jpg scan_box=1390,1384,1524,1452 size=700x355
2026-12-02 15:39:54 UTC  CROP  P16 P16_c01.jpg scan_box=300,1737,531,1843 size=700x321
2026-12-02 15:39:54 UTC  CROP  P17 P17_c01.jpg scan_box=662,1724,884,1821 size=700x306
2026-12-02 15:39:54 UTC  CROP  P18 P18_c01.jpg scan_box=1003,1653,1182,1740 size=700x340
2026-12-02 15:39:54 UTC  CROP  P19 P19_c01.jpg scan_box=1161,1675,1383,1756 size=700x255
2026-12-02 15:39:55 UTC  CROP  P20 P20_c01.jpg scan_box=1456,1672,1660,1764 size=700x316
2026-12-02 15:39:55 UTC  CROP  P21 P21_c01.jpg scan_box=1571,1769,1656,1859 size=661x700
2026-12-02 15:39:55 UTC  CROP  P22 P22_c01.jpg scan_box=315,1952,442,2010 size=700x320
2026-12-02 15:39:55 UTC  CROP  P23 P23_c01.jpg scan_box=460,2065,779,2177 size=700x246
2026-12-02 15:39:55 UTC  CROP  P23 P23_c02.jpg scan_box=853,2044,1165,2164 size=700x269
2026-12-02 15:39:55 UTC  CROP  P25 P25_c01.jpg scan_box=11,944,343,1339 size=588x700 on=page.jpg
2026-12-02 15:42:03 UTC  READINGS  places=21 letters=29 seen_sha256=e64d6ca198b74badab8968f3fa2f9dbbc1c424c9205931e29e0e842f5e8b00e2
2026-12-02 15:44:17 UTC  CROP  X01 X01_c01.jpg scan_box=1035,1765,1556,1859 size=700x126 on=G03
2026-12-02 15:44:17 UTC  CROP  X02 X02_c01.jpg scan_box=997,1952,1304,2035 size=700x189 on=G03
2026-12-02 15:44:17 UTC  CROP  P25 P25_c02.jpg scan_box=35,1080,211,1204 size=700x493 on=page.jpg
2026-12-02 15:46:59 UTC  APPLY  places=21 changed=16 page_sha256=d150ff5d9260a8056cde7126b3063b40ab601e9d3d5151b97e37f53e601c1e2a answers_sha256=f6ad4cad6c7992f6ca69be5824e502bfc71a7a355d1abcbf53da67ba868c6f9f unknown_commands=0
2026-12-02 15:46:59 UTC  DONE  all conditions hold
```
