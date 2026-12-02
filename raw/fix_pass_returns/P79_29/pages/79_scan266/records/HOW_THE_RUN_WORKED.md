# How the run worked: P79_29_79_266

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_29_79_266

Page: cote 79, scan 266. Written by tools/done.py from out/progress.log, 2026-12-02 08:33:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 3 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 4 |
| low | 4 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:08:06 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=19
2026-12-02 08:09:41 UTC  CROP  P01 P01_c01.jpg scan_box=657,28,1022,231 size=700x389
2026-12-02 08:09:42 UTC  CROP  P01 P01_c02.jpg scan_box=733,120,1123,253 size=700x239
2026-12-02 08:09:42 UTC  CROP  P02 P02_c01.jpg scan_box=591,254,1040,339 size=700x133
2026-12-02 08:09:42 UTC  CROP  P03 P03_c01.jpg scan_box=531,438,924,542 size=700x185
2026-12-02 08:09:42 UTC  CROP  P03 P03_c02.jpg scan_box=1033,420,1436,513 size=700x162
2026-12-02 08:09:42 UTC  CROP  P04 P04_c01.jpg scan_box=558,593,1047,692 size=700x142
2026-12-02 08:09:43 UTC  CROP  P05 P05_c01.jpg scan_box=349,702,611,775 size=700x195
2026-12-02 08:09:43 UTC  CROP  P07 P07_c01.jpg scan_box=930,872,1212,954 size=700x204
2026-12-02 08:09:43 UTC  CROP  P07 P07_c02.jpg scan_box=552,893,903,975 size=700x164
2026-12-02 08:09:43 UTC  CROP  P08 P08_c01.jpg scan_box=558,1001,712,1057 size=700x255
2026-12-02 08:09:43 UTC  CROP  P13 P13_c01.jpg scan_box=571,1367,1088,1453 size=700x116
2026-12-02 08:09:43 UTC  CROP  P14 P14_c01.jpg scan_box=801,1604,1221,1696 size=700x153
2026-12-02 08:09:44 UTC  CROP  P14 P14_c02.jpg scan_box=1185,1581,1647,1697 size=700x176
2026-12-02 08:09:44 UTC  CROP  P16 P16_c01.jpg scan_box=701,1725,1165,1817 size=700x139
2026-12-02 08:09:44 UTC  CROP  P18 P18_c01.jpg scan_box=965,1869,1054,1961 size=677x700
2026-12-02 08:09:45 UTC  CROP  P19 P19_c01.jpg scan_box=533,2080,814,2149 size=700x172
2026-12-02 08:09:45 UTC  CROP  P19 P19_c02.jpg scan_box=1238,2055,1538,2168 size=700x264
2026-12-02 08:09:45 UTC  CROP  P19 P19_c03.jpg scan_box=846,2158,1377,2236 size=700x103
2026-12-02 08:10:47 UTC  CROP  P07 P07_c03.jpg scan_box=1050,864,1230,935 size=700x276
2026-12-02 08:11:35 UTC  READINGS  places=12 letters=23 seen_sha256=f5992206b11f4a571741a9ed40fd21cb2309addb56d425efcc25fdc80be93a6f
2026-12-02 08:15:00 UTC  APPLY  places=12 changed=5 page_sha256=da0fd9392f72c15c7e5983ef4eb862f8f19fe98768e2fe74af2a8ebdbea193cd answers_sha256=44dfbe110db0a955dd896cdca19b3be5dfeb8f2ee5f0afa5bd51e43ea243ad4d unknown_commands=0
2026-12-02 08:15:00 UTC  DONE  all conditions hold
2026-12-02 08:33:35 UTC  DONE  all conditions hold
```
