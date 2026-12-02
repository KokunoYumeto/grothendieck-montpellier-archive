# How the run worked: Q64_02_64_131

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_02_64_131

Page: cote 64, scan 131. Written by tools/done.py from out/progress.log, 2026-12-02 12:04:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 17 |
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 9 |
| PLAIN | 1 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 20 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 11 |
| kept, without a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:27:40 UTC  PLACES  places=23 pictures=5 his=0 placed_by_map=28
2026-12-02 11:29:02 UTC  CROP  P02 P02_c01.jpg scan_box=348,229,414,294 size=700x689
2026-12-02 11:29:02 UTC  CROP  P03 P03_c01.jpg scan_box=532,197,634,267 size=700x480
2026-12-02 11:29:02 UTC  CROP  P05 P05_c01.jpg scan_box=417,324,496,395 size=700x629
2026-12-02 11:29:02 UTC  CROP  P06 P06_c01.jpg scan_box=341,436,432,511 size=700x577
2026-12-02 11:29:03 UTC  CROP  P07 P07_c01.jpg scan_box=312,492,924,599 size=700x122
2026-12-02 11:29:03 UTC  CROP  P09 P09_c01.jpg scan_box=790,583,884,658 size=700x559
2026-12-02 11:29:03 UTC  CROP  P11 P11_c01.jpg scan_box=750,748,905,849 size=700x456
2026-12-02 11:29:03 UTC  CROP  P11 P11_c02.jpg scan_box=574,782,721,853 size=700x338
2026-12-02 11:29:03 UTC  CROP  P13 P13_c01.jpg scan_box=865,947,964,1029 size=700x580
2026-12-02 11:29:04 UTC  CROP  P16 P16_c01.jpg scan_box=1376,1276,1611,1375 size=700x295
2026-12-02 11:29:04 UTC  CROP  P17 P17_c01.jpg scan_box=555,1513,742,1586 size=700x273
2026-12-02 11:29:04 UTC  CROP  P19 P19_c01.jpg scan_box=214,1644,444,1698 size=700x164
2026-12-02 11:29:04 UTC  CROP  P21 P21_c01.jpg scan_box=856,1570,955,1638 size=700x481
2026-12-02 11:29:04 UTC  CROP  P23 P23_c01.jpg scan_box=393,1689,543,1780 size=700x425
2026-12-02 11:29:05 UTC  CROP  P24 P24_c01.jpg scan_box=840,1795,992,1866 size=700x327
2026-12-02 11:29:05 UTC  CROP  P26 P26_c01.jpg scan_box=803,2038,1070,2114 size=700x199
2026-12-02 11:29:05 UTC  CROP  P27 P27_c01.jpg scan_box=190,2101,382,2202 size=700x368
2026-12-02 11:29:05 UTC  CROP  P28 P28_c01.jpg scan_box=209,2219,451,2288 size=700x200
2026-12-02 11:29:05 UTC  CROP  X01 X01_c01.jpg scan_box=1467,234,1569,303 size=700x474 on=G01
2026-12-02 11:30:11 UTC  READINGS  places=23 letters=45 seen_sha256=4cdfa061cd1a7837fcd04f1b164c31dd3d9644c2fd8c8cdd3d603bf5920eb759
2026-12-02 11:33:25 UTC  APPLY  places=23 changed=7 page_sha256=e39fbc398ae6d0b717412d9a08585693a6d7afd9be4ee26eecc060407d6badc8 answers_sha256=f74c6eb1ce5bffd9087e6c459f86d4cc2eb82721fa06f40e97064523a7af7dd0 unknown_commands=0
2026-12-02 11:33:25 UTC  DONE  all conditions hold
2026-12-02 12:04:19 UTC  DONE  all conditions hold
```
