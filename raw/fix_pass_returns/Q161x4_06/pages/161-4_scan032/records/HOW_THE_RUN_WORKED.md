# How the run worked: Q161x4_06_161-4_032

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x4_06_161-4_032

Page: cote 161-4, scan 32. Written by tools/done.py from out/progress.log, 2026-12-02 08:58:23 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 7 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 11 |
| low | 4 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:42:10 UTC  PLACES  places=21 pictures=6 his=0 placed_by_map=30
2026-12-02 08:43:51 UTC  CROP  P01 P01_c01.jpg scan_box=548,278,952,382 size=700x180
2026-12-02 08:43:51 UTC  CROP  P01 P01_c02.jpg scan_box=1186,250,1531,439 size=700x383
2026-12-02 08:43:51 UTC  CROP  P05 P05_c01.jpg scan_box=262,651,328,720 size=670x700
2026-12-02 08:43:51 UTC  CROP  P09 P09_c01.jpg scan_box=575,894,855,1096 size=700x505
2026-12-02 08:43:51 UTC  CROP  P11 P11_c01.jpg scan_box=1089,1099,1182,1168 size=700x519
2026-12-02 08:43:52 UTC  CROP  P14 P14_c01.jpg scan_box=886,1166,969,1219 size=700x447
2026-12-02 08:43:52 UTC  CROP  P15 P15_c01.jpg scan_box=1229,1189,1316,1286 size=628x700
2026-12-02 08:43:52 UTC  CROP  P16 P16_c01.jpg scan_box=1374,1223,1676,1299 size=700x176
2026-12-02 08:43:52 UTC  CROP  P17 P17_c01.jpg scan_box=761,1306,841,1363 size=700x499
2026-12-02 08:43:52 UTC  CROP  P18 P18_c01.jpg scan_box=1150,1340,1315,1405 size=700x276
2026-12-02 08:43:52 UTC  CROP  P19 P19_c01.jpg scan_box=272,1394,478,1488 size=700x319
2026-12-02 08:43:53 UTC  CROP  P20 P20_c01.jpg scan_box=662,1463,1172,1574 size=700x152
2026-12-02 08:43:53 UTC  CROP  P20 P20_c02.jpg scan_box=1359,1527,1623,1677 size=700x398
2026-12-02 08:43:53 UTC  CROP  P21 P21_c01.jpg scan_box=845,1587,1111,1737 size=700x395 on=G04
2026-12-02 08:43:53 UTC  CROP  P22 P22_c01.jpg scan_box=1214,1644,1271,1721 size=518x700 on=G04
2026-12-02 08:43:53 UTC  CROP  P25 P25_c01.jpg scan_box=1326,1780,1418,1856 size=700x578
2026-12-02 08:43:53 UTC  CROP  P26 P26_c01.jpg scan_box=261,1843,490,1913 size=700x214
2026-12-02 08:43:54 UTC  CROP  P27 P27_c01.jpg scan_box=704,1871,774,1935 size=700x640
2026-12-02 08:43:54 UTC  CROP  P29 P29_c01.jpg scan_box=964,1959,1084,2045 size=700x502
2026-12-02 08:43:54 UTC  CROP  P30 P30_c01.jpg scan_box=377,2055,663,2158 size=700x252
2026-12-02 08:43:54 UTC  CROP  P31 P31_c01.jpg scan_box=7,1188,362,1512 size=700x639 on=page.jpg
2026-12-02 08:43:54 UTC  CROP  P32 P32_c01.jpg scan_box=7,1468,283,1815 size=557x700 on=page.jpg
2026-12-02 08:43:54 UTC  CROP  P33 P33_c01.jpg scan_box=1138,1946,1681,2094 size=700x191 on=G05
2026-12-02 08:43:55 UTC  CROP  P33 P33_c02.jpg scan_box=1290,2054,1696,2217 size=700x281 on=G05
2026-12-02 08:43:55 UTC  CROP  X01 X01_c01.jpg scan_box=212,47,790,181 size=700x162 on=page.jpg
2026-12-02 08:43:55 UTC  CROP  X01 X01_c02.jpg scan_box=758,47,1329,181 size=700x164 on=page.jpg
2026-12-02 08:46:14 UTC  CROP  P31 P31_c02.jpg scan_box=66,1263,311,1457 size=700x554 on=page.jpg
2026-12-02 08:46:59 UTC  READINGS  places=21 letters=40 seen_sha256=5dbab183cf81e2f1163c86cd9a142119c484e383f2a806711f2ad9c390d99405
2026-12-02 08:52:09 UTC  APPLY  places=21 changed=12 page_sha256=80bc0efb3304da5b56b8c5601e2c5a39ccb3665189d153439774307c34872770 answers_sha256=2427be80b87e81f6ceefaecfc212a014dbac3f3be731cdd664e7464abe0ffcb4 unknown_commands=0
2026-12-02 08:52:09 UTC  DONE  all conditions hold
2026-12-02 08:57:47 UTC  DONE  all conditions hold
2026-12-02 08:58:23 UTC  DONE  all conditions hold
```
