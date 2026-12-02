# How the run worked: Q98_07_98_044

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q98_07_98_044

Page: cote 98, scan 44. Written by tools/done.py from out/progress.log, 2026-12-02 12:36:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 4 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 11 |
| low | 4 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:12:11 UTC  PLACES  places=17 pictures=4 his=0 placed_by_map=28
2026-12-02 12:15:25 UTC  CROP  P01 P01_c01.jpg scan_box=1189,88,1585,160 size=700x127
2026-12-02 12:15:26 UTC  CROP  P02 P02_c01.jpg scan_box=1344,159,1624,243 size=700x210
2026-12-02 12:15:26 UTC  CROP  P05 P05_c01.jpg scan_box=1381,366,1603,427 size=700x192
2026-12-02 12:15:26 UTC  CROP  P06 P06_c01.jpg scan_box=951,392,1190,457 size=700x190
2026-12-02 12:15:26 UTC  CROP  P08 P08_c01.jpg scan_box=884,434,1019,525 size=700x472 on=G02
2026-12-02 12:15:27 UTC  CROP  P09 P09_c01.jpg scan_box=1311,553,1607,639 size=700x203
2026-12-02 12:15:27 UTC  CROP  P10 P10_c01.jpg scan_box=213,729,514,816 size=700x202
2026-12-02 12:15:27 UTC  CROP  P13 P13_c01.jpg scan_box=443,802,686,898 size=700x277 on=G03
2026-12-02 12:15:27 UTC  CROP  P13 P13_c02.jpg scan_box=685,812,969,899 size=700x214 on=G03
2026-12-02 12:15:28 UTC  CROP  P14 P14_c01.jpg scan_box=1001,842,1101,914 size=700x504 on=G03
2026-12-02 12:15:28 UTC  CROP  P15 P15_c01.jpg scan_box=1166,831,1378,913 size=700x271 on=G03
2026-12-02 12:15:28 UTC  CROP  P18 P18_c01.jpg scan_box=242,1024,442,1106 size=700x287
2026-12-02 12:15:28 UTC  CROP  P19 P19_c01.jpg scan_box=604,1030,786,1093 size=700x242
2026-12-02 12:15:29 UTC  CROP  P21 P21_c01.jpg scan_box=914,1089,1080,1157 size=700x287
2026-12-02 12:15:29 UTC  CROP  P24 P24_c01.jpg scan_box=121,1172,396,1393 size=700x563 on=page.jpg
2026-12-02 12:15:29 UTC  CROP  P28 P28_c01.jpg scan_box=465,1446,650,1566 size=700x454
2026-12-02 12:15:29 UTC  CROP  P29 P29_c01.jpg scan_box=419,1575,616,1687 size=700x398
2026-12-02 12:15:30 UTC  CROP  P30 P30_c01.jpg scan_box=925,1595,1035,1654 size=700x375
2026-12-02 12:21:01 UTC  READINGS  places=17 letters=34 seen_sha256=46da2efa9459ec09603c2a1eb1738a2647e83fd1f1d0fb98ccda2192e3b37757
2026-12-02 12:25:41 UTC  CROP  P15 P15_c02.jpg scan_box=1314,834,1384,912 size=628x700 on=G03
2026-12-02 12:25:42 UTC  CROP  X01 X01_c01.jpg scan_box=427,744,509,813 size=700x589 on=G03
2026-12-02 12:34:00 UTC  APPLY  places=17 changed=11 page_sha256=6b79deec9f85a798a09fdf509854dfed06ecd10e9b91b6c8e7818c68a84bb995 answers_sha256=a78eef07c421ad05ddd5901d9ab7eeeb58a17e66201403d0aa2ea4af444c63b8 unknown_commands=0
2026-12-02 12:34:00 UTC  DONE  all conditions hold
2026-12-02 12:36:10 UTC  DONE  all conditions hold
```
