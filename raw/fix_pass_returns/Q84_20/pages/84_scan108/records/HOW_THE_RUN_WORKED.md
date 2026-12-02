# How the run worked: Q84_20_84_108

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q84_20_84_108

Page: cote 84, scan 108. Written by tools/done.py from out/progress.log, 2026-12-02 11:57:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 28 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 34 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

28 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 8 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 1 |
| SENSE | 4 |
| SKELETON | 6 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 17 |
| low | 3 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 13 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:28:31 UTC  PLACES  places=28 pictures=6 his=0 placed_by_map=32
2026-12-02 11:29:55 UTC  CROP  P01 P01_c01.jpg scan_box=217,23,805,133 size=700x131
2026-12-02 11:29:55 UTC  CROP  P01 P01_c02.jpg scan_box=798,29,1590,120 size=700x80
2026-12-02 11:29:55 UTC  CROP  P02 P02_c01.jpg scan_box=847,119,1183,172 size=700x110
2026-12-02 11:29:55 UTC  CROP  P03 P03_c01.jpg scan_box=456,202,664,286 size=700x283
2026-12-02 11:29:55 UTC  CROP  P05 P05_c01.jpg scan_box=430,277,1015,377 size=700x120
2026-12-02 11:29:56 UTC  CROP  P06 P06_c01.jpg scan_box=283,304,362,386 size=674x700
2026-12-02 11:29:56 UTC  CROP  P08 P08_c01.jpg scan_box=202,528,1342,622 size=700x58
2026-12-02 11:29:56 UTC  CROP  P10 P10_c01.jpg scan_box=608,720,1135,824 size=700x138
2026-12-02 11:29:56 UTC  CROP  P11 P11_c01.jpg scan_box=474,863,667,936 size=700x265
2026-12-02 11:29:56 UTC  CROP  P13 P13_c01.jpg scan_box=1240,837,1666,1000 size=700x268
2026-12-02 11:29:57 UTC  CROP  P14 P14_c01.jpg scan_box=564,1097,974,1198 size=700x172
2026-12-02 11:29:57 UTC  CROP  P15 P15_c01.jpg scan_box=732,1191,886,1254 size=700x286
2026-12-02 11:29:57 UTC  CROP  P16 P16_c01.jpg scan_box=635,1186,1280,1377 size=700x207
2026-12-02 11:29:57 UTC  CROP  P17 P17_c01.jpg scan_box=188,1408,401,1489 size=700x266
2026-12-02 11:29:57 UTC  CROP  P18 P18_c01.jpg scan_box=655,1375,781,1441 size=700x367
2026-12-02 11:29:58 UTC  CROP  P19 P19_c01.jpg scan_box=1290,1324,1517,1396 size=700x222
2026-12-02 11:29:58 UTC  CROP  P20 P20_c01.jpg scan_box=204,1566,493,1662 size=700x233
2026-12-02 11:29:58 UTC  CROP  P22 P22_c01.jpg scan_box=498,1667,768,1757 size=700x233
2026-12-02 11:29:58 UTC  CROP  P23 P23_c01.jpg scan_box=1036,1625,1331,1709 size=700x199
2026-12-02 11:29:58 UTC  CROP  P25 P25_c01.jpg scan_box=425,1860,540,1943 size=700x505
2026-12-02 11:29:58 UTC  CROP  P26 P26_c01.jpg scan_box=551,1828,1021,1941 size=700x168
2026-12-02 11:29:59 UTC  CROP  P27 P27_c01.jpg scan_box=847,1878,1302,2010 size=700x203
2026-12-02 11:29:59 UTC  CROP  P28 P28_c01.jpg scan_box=209,2022,503,2121 size=700x236
2026-12-02 11:29:59 UTC  CROP  P29 P29_c01.jpg scan_box=437,2041,1082,2186 size=700x157
2026-12-02 11:29:59 UTC  CROP  P30 P30_c01.jpg scan_box=497,2170,940,2271 size=700x160
2026-12-02 11:30:00 UTC  CROP  P30 P30_c02.jpg scan_box=973,2137,1400,2226 size=700x146
2026-12-02 11:30:00 UTC  CROP  P31 P31_c01.jpg scan_box=707,2243,882,2324 size=700x324
2026-12-02 11:30:00 UTC  CROP  P33 P33_c01.jpg scan_box=26,1705,461,1977 size=700x438
2026-12-02 11:30:00 UTC  CROP  P34 P34_c01.jpg scan_box=12,1859,399,2172 size=700x566
2026-12-02 11:30:00 UTC  CROP  P35 P35_c01.jpg scan_box=10,1971,328,2246 size=700x605
2026-12-02 11:31:08 UTC  CROP  P33 P33_c02.jpg scan_box=1166,791,1663,999 size=700x293 on=G02
2026-12-02 11:31:08 UTC  CROP  P34 P34_c02.jpg scan_box=1320,1197,1654,1351 size=700x323 on=G03
2026-12-02 11:31:08 UTC  CROP  P13 P13_c02.jpg scan_box=372,1050,452,1121 size=700x621 on=G03
2026-12-02 11:31:09 UTC  CROP  P03 P03_c02.jpg scan_box=1212,206,1671,300 size=700x143 on=G01
2026-12-02 11:31:45 UTC  READINGS  places=28 letters=56 seen_sha256=71f26fbb9eb48f5aaf7f2e28accb7a6823add1bf6d637e00d57248fd13b8a184
2026-12-02 11:35:47 UTC  APPLY  places=28 changed=15 page_sha256=d316276a82b020ae5eaf0405527a1c2a50a239d36f7c0c6398e8e240409d90c1 answers_sha256=86bd81c1132069e8300c5ece21999087e6b6f005696a43992430e105a0bcc086 unknown_commands=0
2026-12-02 11:35:47 UTC  DONE  all conditions hold
2026-12-02 11:56:19 UTC  APPLY  places=28 changed=15 page_sha256=d316276a82b020ae5eaf0405527a1c2a50a239d36f7c0c6398e8e240409d90c1 answers_sha256=82af41e3e57a64350d77f74642696a36aaca1db2cdb1aed3d811ea6ad0c675c9 unknown_commands=0
2026-12-02 11:56:19 UTC  DONE  all conditions hold
2026-12-02 11:57:12 UTC  DONE  all conditions hold
```
