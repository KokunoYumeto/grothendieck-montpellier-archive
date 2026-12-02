# How the run worked: Q161x2_08_161-2_077

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x2_08_161-2_077

Page: cote 161-2, scan 77. Written by tools/done.py from out/progress.log, 2026-12-02 09:00:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 4 |
| SKELETON | 9 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 17 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 16 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:42:15 UTC  PLACES  places=24 pictures=5 his=0 placed_by_map=35
2026-12-02 08:43:20 UTC  CROP  P05 P05_c01.jpg scan_box=793,402,1404,483 size=700x93
2026-12-02 08:43:20 UTC  CROP  P06 P06_c01.jpg scan_box=559,485,682,545 size=700x341
2026-12-02 08:43:20 UTC  CROP  P07 P07_c01.jpg scan_box=803,482,912,544 size=700x398
2026-12-02 08:43:20 UTC  CROP  P08 P08_c01.jpg scan_box=1381,477,1684,540 size=700x146
2026-12-02 08:43:20 UTC  CROP  P10 P10_c01.jpg scan_box=837,558,999,608 size=700x216
2026-12-02 08:43:21 UTC  CROP  P11 P11_c01.jpg scan_box=764,626,970,682 size=700x190
2026-12-02 08:43:21 UTC  CROP  P12 P12_c01.jpg scan_box=801,649,914,746 size=700x601
2026-12-02 08:43:21 UTC  CROP  P13 P13_c01.jpg scan_box=1252,669,1448,760 size=700x325
2026-12-02 08:43:21 UTC  CROP  P13 P13_c02.jpg scan_box=1242,727,1429,829 size=700x382
2026-12-02 08:43:21 UTC  CROP  P14 P14_c01.jpg scan_box=1537,691,1650,754 size=700x390
2026-12-02 08:43:21 UTC  CROP  P15 P15_c01.jpg scan_box=773,820,882,887 size=700x430
2026-12-02 08:43:21 UTC  CROP  P16 P16_c01.jpg scan_box=1047,818,1177,878 size=700x323
2026-12-02 08:43:22 UTC  CROP  P17 P17_c01.jpg scan_box=202,543,433,667 size=700x376
2026-12-02 08:43:22 UTC  CROP  P17 P17_c02.jpg scan_box=129,651,712,775 size=700x149
2026-12-02 08:43:22 UTC  CROP  P18 P18_c01.jpg scan_box=109,805,193,876 size=700x592
2026-12-02 08:43:22 UTC  CROP  P19 P19_c01.jpg scan_box=176,807,376,866 size=700x206
2026-12-02 08:43:22 UTC  CROP  P20 P20_c01.jpg scan_box=367,805,504,861 size=700x286
2026-12-02 08:43:22 UTC  CROP  P21 P21_c01.jpg scan_box=228,863,424,915 size=700x186
2026-12-02 08:43:23 UTC  CROP  P23 P23_c01.jpg scan_box=302,917,493,975 size=700x213
2026-12-02 08:43:23 UTC  CROP  P25 P25_c01.jpg scan_box=1214,969,1701,1035 size=700x95
2026-12-02 08:43:23 UTC  CROP  P28 P28_c01.jpg scan_box=799,1178,912,1241 size=700x390
2026-12-02 08:43:23 UTC  CROP  P30 P30_c01.jpg scan_box=512,1330,579,1374 size=700x460
2026-12-02 08:43:23 UTC  CROP  P32 P32_c01.jpg scan_box=274,1440,571,1505 size=700x153
2026-12-02 08:43:24 UTC  CROP  P34 P34_c01.jpg scan_box=1267,1517,1351,1571 size=700x450
2026-12-02 08:43:24 UTC  CROP  P35 P35_c01.jpg scan_box=279,1734,648,1854 size=700x228
2026-12-02 08:44:53 UTC  READINGS  places=24 letters=48 seen_sha256=7ecb7a0c18ef3f8f5ebf422dec30d7f29fe73b5d496824f48e77a6e62eed1f39
2026-12-02 08:46:34 UTC  CROP  P16 P16_c02.jpg scan_box=1047,813,1240,894 size=700x294
2026-12-02 08:46:34 UTC  CROP  X01 X01_c01.jpg scan_box=1434,1173,1599,1238 size=700x276 on=G03
2026-12-02 08:48:26 UTC  APPLY  places=24 changed=7 page_sha256=b14a2b7f158a5bac2470bbdae81235dc79bba425b81480707723bbea8bab9088 answers_sha256=fe305e82b5320d395f751f6282e5334b769971339b29910b8675ec3eaf23112b unknown_commands=0
2026-12-02 08:48:26 UTC  DONE  all conditions hold
2026-12-02 09:00:32 UTC  DONE  all conditions hold
```
