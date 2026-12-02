# How the run worked: Q102_02_102_009

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q102_02_102_009

Page: cote 102, scan 9. Written by tools/done.py from out/progress.log, 2026-12-02 09:53:01 UTC.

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
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 10 |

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
| kept, on a close-up | 7 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:08:27 UTC  PLACES  places=21 pictures=4 his=0 placed_by_map=29
2026-12-02 09:09:48 UTC  CROP  P02 P02_c01.jpg scan_box=606,148,841,219 size=700x211
2026-12-02 09:09:48 UTC  CROP  P04 P04_c01.jpg scan_box=1161,151,1245,219 size=700x567
2026-12-02 09:09:49 UTC  CROP  P07 P07_c01.jpg scan_box=262,234,356,279 size=700x335
2026-12-02 09:09:49 UTC  CROP  P08 P08_c01.jpg scan_box=393,208,597,281 size=700x250
2026-12-02 09:09:49 UTC  CROP  P13 P13_c01.jpg scan_box=1230,448,1676,543 size=700x149
2026-12-02 09:09:49 UTC  CROP  P14 P14_c01.jpg scan_box=1437,526,1642,583 size=700x195
2026-12-02 09:09:49 UTC  CROP  P15 P15_c01.jpg scan_box=1448,611,1670,672 size=700x192
2026-12-02 09:09:50 UTC  CROP  P16 P16_c01.jpg scan_box=694,689,754,741 size=700x607
2026-12-02 09:09:50 UTC  CROP  P17 P17_c01.jpg scan_box=1198,652,1586,740 size=700x159
2026-12-02 09:09:50 UTC  CROP  P18 P18_c01.jpg scan_box=829,730,1067,814 size=700x247
2026-12-02 09:09:50 UTC  CROP  P19 P19_c01.jpg scan_box=1313,726,1545,786 size=700x181
2026-12-02 09:09:50 UTC  CROP  P20 P20_c01.jpg scan_box=757,819,1086,886 size=700x143
2026-12-02 09:09:50 UTC  CROP  P21 P21_c01.jpg scan_box=1427,803,1564,869 size=700x337
2026-12-02 09:09:51 UTC  CROP  P23 P23_c01.jpg scan_box=876,1079,1087,1149 size=700x232
2026-12-02 09:09:51 UTC  CROP  P25 P25_c01.jpg scan_box=1383,1115,1550,1224 size=700x457
2026-12-02 09:09:51 UTC  CROP  P26 P26_c01.jpg scan_box=513,1354,631,1417 size=700x374
2026-12-02 09:09:51 UTC  CROP  P27 P27_c01.jpg scan_box=990,1361,1319,1464 size=700x219
2026-12-02 09:09:51 UTC  CROP  P28 P28_c01.jpg scan_box=297,1510,647,1591 size=700x162
2026-12-02 09:09:51 UTC  CROP  P30 P30_c01.jpg scan_box=22,552,312,811 size=700x625 on=page.jpg
2026-12-02 09:09:52 UTC  CROP  P31 P31_c01.jpg scan_box=3,757,316,1002 size=700x548 on=page.jpg
2026-12-02 09:09:52 UTC  CROP  P31 P31_c02.jpg scan_box=7,963,316,1226 size=700x596 on=page.jpg
2026-12-02 09:11:00 UTC  CROP  P31 P31_c03.jpg scan_box=0,1035,255,1242 size=700x568 on=page.jpg
2026-12-02 09:11:53 UTC  READINGS  places=21 letters=40 seen_sha256=6cb5daa0bb280ddffd98925be2b87c69b3342c173ef5558f390d93ebf94c97a1
2026-12-02 09:13:16 UTC  CROP  P13 P13_c02.jpg scan_box=1336,449,1613,506 size=700x144
2026-12-02 09:14:52 UTC  APPLY  places=21 changed=13 page_sha256=99f33ebe5a22511fdf522d27aef993f747d6f26d415898eb361845c0c9fb74c8 answers_sha256=72b0ceb92c85ff3d280862a29de03c9758cce349647783b4fadf8dc47789c404 unknown_commands=0
2026-12-02 09:14:52 UTC  DONE  all conditions hold
2026-12-02 09:48:22 UTC  DONE  all conditions hold
2026-12-02 09:53:01 UTC  DONE  all conditions hold
```
