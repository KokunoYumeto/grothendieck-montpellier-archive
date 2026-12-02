# How the run worked: Q1_44_1_049

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q1_44_1_049

Page: cote 1, scan 49. Written by tools/done.py from out/progress.log, 2026-12-02 08:59:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 31 place pictures, 8 `_his` pictures |
| step 2, cut with crop.py | 33 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

31 places listed.

| by choice | places |
|---|---|
| a letter | 23 |
| mine | 1 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 9 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 8 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 22 |
| low | 4 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 25 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:44:56 UTC  PLACES  places=31 pictures=5 his=8 placed_by_map=40
2026-12-02 08:46:22 UTC  CROP  P01 P01_c01.jpg scan_box=209,40,354,114 size=700x357
2026-12-02 08:46:22 UTC  CROP  P02 P02_c01.jpg scan_box=615,36,732,100 size=700x383
2026-12-02 08:46:23 UTC  CROP  P03 P03_c01.jpg scan_box=1232,69,1318,113 size=700x358
2026-12-02 08:46:23 UTC  CROP  P04 P04_c01.jpg scan_box=753,101,1022,151 size=700x130
2026-12-02 08:46:23 UTC  CROP  P05 P05_c01.jpg scan_box=1008,97,1206,155 size=700x205
2026-12-02 08:46:23 UTC  CROP  P06 P06_c01.jpg scan_box=1496,135,1626,200 size=700x350
2026-12-02 08:46:23 UTC  CROP  P07 P07_c01.jpg scan_box=286,132,412,192 size=700x333
2026-12-02 08:46:23 UTC  CROP  P08 P08_c01.jpg scan_box=391,154,622,195 size=700x124
2026-12-02 08:46:23 UTC  CROP  P09 P09_c01.jpg scan_box=1237,222,1646,315 size=700x159
2026-12-02 08:46:24 UTC  CROP  P09 P09_c02.jpg scan_box=249,296,886,368 size=700x79
2026-12-02 08:46:24 UTC  CROP  P13 P13_c01.jpg scan_box=601,508,750,582 size=700x348
2026-12-02 08:46:24 UTC  CROP  P15 P15_c01.jpg scan_box=1182,725,1663,802 size=700x112
2026-12-02 08:46:24 UTC  CROP  P16 P16_c01.jpg scan_box=1340,894,1581,953 size=700x171
2026-12-02 08:46:24 UTC  CROP  P19 P19_c01.jpg scan_box=809,928,939,998 size=700x377
2026-12-02 08:46:24 UTC  CROP  P20 P20_c01.jpg scan_box=301,1022,421,1097 size=700x438
2026-12-02 08:46:25 UTC  CROP  P22 P22_c01.jpg scan_box=976,1008,1628,1101 size=700x100
2026-12-02 08:46:25 UTC  CROP  P23 P23_c01.jpg scan_box=324,1109,738,1188 size=700x134
2026-12-02 08:46:25 UTC  CROP  P25 P25_c01.jpg scan_box=1293,1125,1434,1181 size=700x278
2026-12-02 08:46:25 UTC  CROP  P26 P26_c01.jpg scan_box=522,1197,720,1261 size=700x226
2026-12-02 08:46:25 UTC  CROP  P27 P27_c01.jpg scan_box=745,1205,872,1260 size=700x303
2026-12-02 08:46:25 UTC  CROP  P28 P28_c01.jpg scan_box=1035,1207,1194,1273 size=700x291
2026-12-02 08:46:26 UTC  CROP  P29 P29_c01.jpg scan_box=1347,1235,1490,1285 size=700x245
2026-12-02 08:46:26 UTC  CROP  P30 P30_c01.jpg scan_box=1580,1241,1672,1322 size=700x616
2026-12-02 08:46:26 UTC  CROP  P31 P31_c01.jpg scan_box=809,1286,1158,1356 size=700x140
2026-12-02 08:46:26 UTC  CROP  P32 P32_c01.jpg scan_box=609,1380,855,1451 size=700x202
2026-12-02 08:46:26 UTC  CROP  P33 P33_c01.jpg scan_box=361,1484,1024,1566 size=700x87
2026-12-02 08:46:27 UTC  CROP  P34 P34_c01.jpg scan_box=1008,1517,1238,1585 size=700x207
2026-12-02 08:46:27 UTC  CROP  P35 P35_c01.jpg scan_box=370,1586,1196,1641 size=700x47
2026-12-02 08:46:27 UTC  CROP  P36 P36_c01.jpg scan_box=1112,1634,1332,1692 size=700x185
2026-12-02 08:46:27 UTC  CROP  P38 P38_c01.jpg scan_box=403,1716,598,1796 size=700x287
2026-12-02 08:46:27 UTC  CROP  P39 P39_c01.jpg scan_box=1077,1746,1382,1817 size=700x163
2026-12-02 08:46:28 UTC  CROP  P40 P40_c01.jpg scan_box=771,1968,938,2057 size=700x373
2026-12-02 08:46:28 UTC  CROP  P40 P40_c02.jpg scan_box=970,1976,1161,2066 size=700x330
2026-12-02 08:47:56 UTC  READINGS  places=31 letters=62 seen_sha256=e753b625d072d5f1c3699b136634e8f6a3202adf8528f7c82bcfccfb9b5fdedc
2026-12-02 08:49:42 UTC  CROP  X01 X01_c01.jpg scan_box=258,213,367,290 size=700x494 on=G01
2026-12-02 08:49:42 UTC  CROP  X03 X03_c01.jpg scan_box=886,614,976,681 size=700x521 on=G02
2026-12-02 08:51:59 UTC  APPLY  places=31 changed=8 page_sha256=d5787de371962075cd06b79264c1e291dc69a12c891899291003537f476fd1c7 answers_sha256=5597557a91c7ee3a9ae758fba8e4bf2ee956878029204ec3c63e78912de9ba4d unknown_commands=0
2026-12-02 08:51:59 UTC  DONE  all conditions hold
2026-12-02 08:59:49 UTC  DONE  all conditions hold
```
