# How the run worked: Q51_04_51_019

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q51_04_51_019

Page: cote 51, scan 19. Written by tools/done.py from out/progress.log, 2026-12-02 12:02:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 7 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 4 |
| SKELETON | 5 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 14 |
| low | 4 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:32:37 UTC  PLACES  places=23 pictures=8 his=0 placed_by_map=29
2026-12-02 11:34:20 UTC  CROP  P02 P02_c01.jpg scan_box=810,115,1077,169 size=700x142 on=G02
2026-12-02 11:34:21 UTC  CROP  P03 P03_c01.jpg scan_box=900,182,1584,260 size=700x80
2026-12-02 11:34:21 UTC  CROP  P04 P04_c01.jpg scan_box=582,178,859,235 size=700x144
2026-12-02 11:34:21 UTC  CROP  P05 P05_c01.jpg scan_box=795,362,1001,433 size=700x241
2026-12-02 11:34:21 UTC  CROP  P07 P07_c01.jpg scan_box=1107,615,1245,697 size=700x416
2026-12-02 11:34:21 UTC  CROP  P10 P10_c01.jpg scan_box=1252,788,1580,893 size=700x224
2026-12-02 11:34:21 UTC  CROP  P11 P11_c01.jpg scan_box=732,899,864,989 size=700x477
2026-12-02 11:34:22 UTC  CROP  P12 P12_c01.jpg scan_box=393,999,621,1077 size=700x239
2026-12-02 11:34:22 UTC  CROP  P13 P13_c01.jpg scan_box=1394,993,1527,1075 size=700x432
2026-12-02 11:34:22 UTC  CROP  P15 P15_c01.jpg scan_box=663,1178,998,1267 size=700x186
2026-12-02 11:34:22 UTC  CROP  P19 P19_c01.jpg scan_box=605,1806,811,1899 size=700x316
2026-12-02 11:34:22 UTC  CROP  P20 P20_c01.jpg scan_box=1261,1735,1576,1820 size=700x189
2026-12-02 11:34:22 UTC  CROP  P21 P21_c01.jpg scan_box=934,1813,1189,1877 size=700x176
2026-12-02 11:34:23 UTC  CROP  P22 P22_c01.jpg scan_box=1588,1783,1691,1874 size=700x618
2026-12-02 11:34:23 UTC  CROP  P23 P23_c01.jpg scan_box=814,1902,938,1969 size=700x378
2026-12-02 11:34:23 UTC  CROP  P24 P24_c01.jpg scan_box=945,1897,1135,1968 size=700x262
2026-12-02 11:34:23 UTC  CROP  P25 P25_c01.jpg scan_box=856,1979,993,2070 size=700x465
2026-12-02 11:34:23 UTC  CROP  P26 P26_c01.jpg scan_box=1242,2023,1622,2094 size=700x131
2026-12-02 11:34:23 UTC  CROP  P27 P27_c01.jpg scan_box=735,2137,867,2195 size=700x308
2026-12-02 11:34:24 UTC  CROP  P28 P28_c01.jpg scan_box=1364,2134,1480,2195 size=700x368
2026-12-02 11:34:24 UTC  CROP  P30 P30_c01.jpg scan_box=575,15,1155,138 size=700x148 on=page.jpg
2026-12-02 11:34:24 UTC  CROP  P30 P30_c02.jpg scan_box=1100,15,1715,134 size=700x135 on=page.jpg
2026-12-02 11:34:24 UTC  CROP  P32 P32_c01.jpg scan_box=17,608,299,869 size=700x648
2026-12-02 11:34:24 UTC  CROP  P33 P33_c01.jpg scan_box=74,1371,469,1604 size=700x413 on=page.jpg
2026-12-02 11:35:03 UTC  CROP  P33 P33_c02.jpg scan_box=70,1466,481,1703 size=700x404 on=page.jpg
2026-12-02 11:36:14 UTC  READINGS  places=23 letters=46 seen_sha256=d53a30dc7e84b2edc439936446410512711842fd5b728180a3499d18735e309e
2026-12-02 11:40:39 UTC  APPLY  places=23 changed=13 page_sha256=54f3576b7f4cccb7a36baeeab1670d71681d18f34d33650784f3dee0972848c1 answers_sha256=7a8237cb7e4ad89675c065741e9c5267da0e7ff1fee7f5b4e2b3248df80996cf unknown_commands=0
2026-12-02 11:40:40 UTC  DONE  all conditions hold
2026-12-02 12:01:17 UTC  APPLY  places=23 changed=13 page_sha256=54f3576b7f4cccb7a36baeeab1670d71681d18f34d33650784f3dee0972848c1 answers_sha256=0b76c7f6e3c14da4a492d834b459f576b1f41fa2f910449e5e4c1ae2fcec353b unknown_commands=0
2026-12-02 12:01:17 UTC  DONE  all conditions hold
2026-12-02 12:02:22 UTC  DONE  all conditions hold
```
