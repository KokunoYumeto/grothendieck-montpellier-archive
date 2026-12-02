# How the run worked: Q101_04_101_022

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q101_04_101_022

Page: cote 101, scan 22. Written by tools/done.py from out/progress.log, 2026-12-02 12:05:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 1 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 7 |
| SKELETON | 3 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 14 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 15 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:32:17 UTC  PLACES  places=21 pictures=6 his=0 placed_by_map=24
2026-12-02 11:33:45 UTC  CROP  P01 P01_c01.jpg scan_box=1102,110,1407,207 size=700x223
2026-12-02 11:33:45 UTC  CROP  P02 P02_c01.jpg scan_box=307,383,397,473 size=700x700
2026-12-02 11:33:45 UTC  CROP  P03 P03_c01.jpg scan_box=951,341,1571,483 size=700x160
2026-12-02 11:33:45 UTC  CROP  P06 P06_c01.jpg scan_box=565,724,733,807 size=700x346
2026-12-02 11:33:45 UTC  CROP  P06 P06_c02.jpg scan_box=917,726,1096,808 size=700x321
2026-12-02 11:33:45 UTC  CROP  P10 P10_c01.jpg scan_box=306,913,511,995 size=700x280
2026-12-02 11:33:46 UTC  CROP  P11 P11_c01.jpg scan_box=919,916,1170,1002 size=700x240
2026-12-02 11:33:46 UTC  CROP  P12 P12_c01.jpg scan_box=319,1021,998,1095 size=700x76
2026-12-02 11:33:46 UTC  CROP  P13 P13_c01.jpg scan_box=1238,1025,1408,1100 size=700x309
2026-12-02 11:33:46 UTC  CROP  P15 P15_c01.jpg scan_box=1301,1405,1654,1479 size=700x147
2026-12-02 11:33:46 UTC  CROP  P16 P16_c01.jpg scan_box=790,1475,1101,1561 size=700x194
2026-12-02 11:33:46 UTC  CROP  P17 P17_c01.jpg scan_box=803,1513,937,1579 size=700x345
2026-12-02 11:33:46 UTC  CROP  P18 P18_c01.jpg scan_box=1013,1513,1151,1577 size=700x325
2026-12-02 11:33:47 UTC  CROP  P19 P19_c01.jpg scan_box=343,1666,626,1757 size=700x225
2026-12-02 11:33:47 UTC  CROP  P20 P20_c01.jpg scan_box=698,1597,1272,1667 size=700x85
2026-12-02 11:33:47 UTC  CROP  P21 P21_c01.jpg scan_box=696,1660,823,1750 size=700x496
2026-12-02 11:33:47 UTC  CROP  P23 P23_c01.jpg scan_box=378,1930,914,2008 size=700x102
2026-12-02 11:33:47 UTC  CROP  P25 P25_c01.jpg scan_box=31,1652,310,2206 size=353x700 on=page.jpg
2026-12-02 11:33:47 UTC  CROP  P25 P25_c02.jpg scan_box=31,1146,310,1688 size=360x700 on=page.jpg
2026-12-02 11:33:48 UTC  CROP  P25 P25_c03.jpg scan_box=31,620,310,1186 size=345x700 on=page.jpg
2026-12-02 11:33:48 UTC  CROP  P25 P25_c04.jpg scan_box=31,227,310,671 size=440x700 on=page.jpg
2026-12-02 11:35:10 UTC  READINGS  places=21 letters=41 seen_sha256=29b86a1deb3712a372406390f5cf73bb8fe0fbd258db09e187fee87476d4005e
2026-12-02 11:36:15 UTC  CROP  P06 P06_c03.jpg scan_box=704,744,886,791 size=700x181
2026-12-02 11:38:21 UTC  APPLY  places=21 changed=2 page_sha256=46d61afaa272ca130e935d7abaa155198d5265518b652ea18e921e5b06793961 answers_sha256=82a273bfaf635b359a6945965eed46b57448f3f016955a6a7ee7a578a8734f23 unknown_commands=0
2026-12-02 11:38:21 UTC  DONE  all conditions hold
2026-12-02 12:05:48 UTC  DONE  all conditions hold
```
