# How the run worked: Q10s_01_10_008

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q10s_01_10_008

Page: cote 10, scan 8. Written by tools/done.py from out/progress.log, 2026-12-02 15:44:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 10 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 8 |
| low | 3 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 16 |
| kept, on a close-up | 4 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:37:45 UTC  PLACES  places=18 pictures=4 his=0 placed_by_map=34
2026-12-02 15:39:15 UTC  CROP  P02 P02_c01.jpg scan_box=1204,43,1587,140 size=700x177
2026-12-02 15:39:15 UTC  CROP  P06 P06_c01.jpg scan_box=690,524,998,602 size=700x177
2026-12-02 15:39:15 UTC  CROP  P07 P07_c01.jpg scan_box=262,640,620,718 size=700x153
2026-12-02 15:39:15 UTC  CROP  P10 P10_c01.jpg scan_box=1282,556,1628,624 size=700x138
2026-12-02 15:39:15 UTC  CROP  P10 P10_c02.jpg scan_box=284,653,429,717 size=700x309
2026-12-02 15:39:16 UTC  CROP  P12 P12_c01.jpg scan_box=1298,729,1404,788 size=700x390
2026-12-02 15:39:16 UTC  CROP  P13 P13_c01.jpg scan_box=644,826,765,882 size=700x324
2026-12-02 15:39:16 UTC  CROP  P18 P18_c01.jpg scan_box=1075,1001,1288,1055 size=700x177 on=G03
2026-12-02 15:39:16 UTC  CROP  P19 P19_c01.jpg scan_box=17,1055,342,1194 size=700x299
2026-12-02 15:39:16 UTC  CROP  P20 P20_c01.jpg scan_box=555,1029,1038,1101 size=700x104 on=G03
2026-12-02 15:39:16 UTC  CROP  P23 P23_c01.jpg scan_box=1110,1070,1479,1164 size=700x178 on=G03
2026-12-02 15:39:16 UTC  CROP  P27 P27_c01.jpg scan_box=1029,1328,1371,1407 size=700x162
2026-12-02 15:39:17 UTC  CROP  P28 P28_c01.jpg scan_box=264,1474,513,1554 size=700x225
2026-12-02 15:39:17 UTC  CROP  P29 P29_c01.jpg scan_box=894,1726,1251,1830 size=700x204
2026-12-02 15:39:17 UTC  CROP  P29 P29_c02.jpg scan_box=1137,1797,1623,1896 size=700x143
2026-12-02 15:39:17 UTC  CROP  P31 P31_c01.jpg scan_box=710,1963,1176,2063 size=700x150
2026-12-02 15:39:17 UTC  CROP  P32 P32_c01.jpg scan_box=335,2057,694,2126 size=700x135
2026-12-02 15:39:17 UTC  CROP  P33 P33_c01.jpg scan_box=1235,2048,1358,2107 size=700x336
2026-12-02 15:39:18 UTC  CROP  P34 P34_c01.jpg scan_box=1556,2057,1646,2125 size=700x529
2026-12-02 15:40:20 UTC  CROP  P20 P20_c02.jpg scan_box=728,1024,1264,1099 size=700x98 on=G03
2026-12-02 15:41:05 UTC  READINGS  places=18 letters=20 seen_sha256=a7d6f7f6c3de5f2f6e64337bb62463c7025028e192068a0af9e86d3e1e2d6da6
2026-12-02 15:43:02 UTC  CROP  X01 X01_c01.jpg scan_box=273,931,369,981 size=700x365 on=G02
2026-12-02 15:43:02 UTC  CROP  X02 X02_c01.jpg scan_box=392,967,445,1013 size=700x608 on=G03
2026-12-02 15:43:02 UTC  CROP  X03 X03_c01.jpg scan_box=288,1263,365,1318 size=700x500 on=G03
2026-12-02 15:44:45 UTC  APPLY  places=18 changed=16 page_sha256=64c255c205c632156f8876040a677d6c24370daaeb2e2fb6ac92eef73c7565ec answers_sha256=d6d60828ca5d6630af8ef7d94d9cedea42ddcfda4bfa8b9c38cbc8addd215137 unknown_commands=0
2026-12-02 15:44:45 UTC  DONE  all conditions hold
```
