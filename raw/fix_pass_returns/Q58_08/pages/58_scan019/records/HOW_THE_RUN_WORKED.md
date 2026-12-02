# How the run worked: Q58_08_58_019

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q58_08_58_019

Page: cote 58, scan 19. Written by tools/done.py from out/progress.log, 2026-12-02 09:01:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 8 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 8 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 13 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:41:03 UTC  PLACES  places=21 pictures=5 his=0 placed_by_map=28
2026-12-02 08:42:08 UTC  CROP  P01 P01_c01.jpg scan_box=696,104,806,191 size=700x554
2026-12-02 08:42:08 UTC  CROP  P02 P02_c01.jpg scan_box=989,31,1400,115 size=700x143
2026-12-02 08:42:08 UTC  CROP  P02 P02_c02.jpg scan_box=1379,26,1668,123 size=700x235
2026-12-02 08:42:08 UTC  CROP  P03 P03_c01.jpg scan_box=250,210,355,444 size=314x700
2026-12-02 08:42:08 UTC  CROP  P04 P04_c01.jpg scan_box=636,217,777,314 size=700x482
2026-12-02 08:42:09 UTC  CROP  P05 P05_c01.jpg scan_box=859,224,979,302 size=700x455
2026-12-02 08:42:09 UTC  CROP  P06 P06_c01.jpg scan_box=281,348,438,439 size=700x406
2026-12-02 08:42:09 UTC  CROP  P08 P08_c01.jpg scan_box=1090,324,1515,420 size=700x158
2026-12-02 08:42:09 UTC  CROP  P09 P09_c01.jpg scan_box=1217,528,1534,643 size=700x254
2026-12-02 08:42:09 UTC  CROP  P11 P11_c01.jpg scan_box=342,739,563,830 size=700x288 on=G02
2026-12-02 08:42:09 UTC  CROP  P13 P13_c01.jpg scan_box=1186,701,1351,788 size=700x369 on=G02
2026-12-02 08:42:10 UTC  CROP  P18 P18_c01.jpg scan_box=691,943,795,1011 size=700x458 on=G03
2026-12-02 08:42:10 UTC  CROP  P19 P19_c01.jpg scan_box=1247,910,1385,975 size=700x330 on=G03
2026-12-02 08:42:10 UTC  CROP  P20 P20_c01.jpg scan_box=916,1034,1083,1102 size=700x285 on=G03
2026-12-02 08:42:10 UTC  CROP  P21 P21_c01.jpg scan_box=288,1199,586,1305 size=700x249 on=G04
2026-12-02 08:42:10 UTC  CROP  P22 P22_c01.jpg scan_box=588,1189,945,1329 size=700x275 on=G04
2026-12-02 08:42:10 UTC  CROP  P23 P23_c01.jpg scan_box=340,1315,752,1440 size=700x212 on=G04
2026-12-02 08:42:10 UTC  CROP  P25 P25_c01.jpg scan_box=930,1452,1404,1548 size=700x142
2026-12-02 08:42:11 UTC  CROP  P26 P26_c01.jpg scan_box=675,1668,863,1750 size=700x305
2026-12-02 08:42:11 UTC  CROP  P27 P27_c01.jpg scan_box=406,1772,714,1862 size=700x205
2026-12-02 08:42:11 UTC  CROP  P28 P28_c01.jpg scan_box=1263,1784,1411,1886 size=700x482
2026-12-02 08:42:11 UTC  CROP  P29 P29_c01.jpg scan_box=1542,32,1674,114 size=700x435 on=G01
2026-12-02 08:43:36 UTC  READINGS  places=21 letters=41 seen_sha256=1fa2f6434b6563c1adaf155678bb8c0147b2757882b8e492109b4720f96c3733
2026-12-02 08:45:26 UTC  CROP  P27 P27_c02.jpg scan_box=1419,1598,1616,1692 size=700x334
2026-12-02 08:47:10 UTC  APPLY  places=21 changed=13 page_sha256=688f793c0927765b9e580f20ede0fd4d572ef9b7521fd86a8a368453b5b15823 answers_sha256=fd7a48793a246b4e296d3b431be1cb1283688952ecf529bb75a9b8a29de6017b unknown_commands=0
2026-12-02 08:47:11 UTC  DONE  all conditions hold
2026-12-02 09:01:24 UTC  DONE  all conditions hold
```
