# How the run worked: Q84_08_84_092

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q84_08_84_092

Page: cote 84, scan 92. Written by tools/done.py from out/progress.log, 2026-12-02 12:05:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 7 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 2 |
| SKELETON | 7 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 18 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 9 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:20:56 UTC  PLACES  places=19 pictures=4 his=0 placed_by_map=26
2026-12-02 11:22:21 UTC  CROP  P02 P02_c01.jpg scan_box=1204,215,1680,339 size=700x182
2026-12-02 11:22:21 UTC  CROP  P03 P03_c01.jpg scan_box=693,286,974,379 size=700x232
2026-12-02 11:22:21 UTC  CROP  P05 P05_c01.jpg scan_box=854,483,969,568 size=700x517
2026-12-02 11:22:21 UTC  CROP  P06 P06_c01.jpg scan_box=803,587,1445,683 size=700x105
2026-12-02 11:22:21 UTC  CROP  P07 P07_c01.jpg scan_box=478,681,987,775 size=700x129
2026-12-02 11:22:21 UTC  CROP  P08 P08_c01.jpg scan_box=1442,670,1675,760 size=700x270
2026-12-02 11:22:22 UTC  CROP  P09 P09_c01.jpg scan_box=1438,891,1673,983 size=700x274
2026-12-02 11:22:22 UTC  CROP  P11 P11_c01.jpg scan_box=698,1095,1043,1206 size=700x225
2026-12-02 11:22:22 UTC  CROP  P12 P12_c01.jpg scan_box=916,1374,1144,1471 size=700x298
2026-12-02 11:22:22 UTC  CROP  P13 P13_c01.jpg scan_box=1088,1516,1351,1602 size=700x229
2026-12-02 11:22:22 UTC  CROP  P18 P18_c01.jpg scan_box=289,1996,501,2113 size=700x386
2026-12-02 11:22:22 UTC  CROP  P21 P21_c01.jpg scan_box=895,2092,979,2176 size=700x700
2026-12-02 11:22:23 UTC  CROP  P23 P23_c01.jpg scan_box=1062,2090,1156,2174 size=700x626
2026-12-02 11:22:23 UTC  CROP  P25 P25_c01.jpg scan_box=447,2238,704,2322 size=700x229
2026-12-02 11:22:23 UTC  CROP  P26 P26_c01.jpg scan_box=1378,2205,1527,2321 size=700x545
2026-12-02 11:23:33 UTC  CROP  P04 P04_c01.jpg scan_box=1318,212,1680,356 size=700x278
2026-12-02 11:23:33 UTC  CROP  P10 P10_c01.jpg scan_box=886,992,1097,1083 size=700x302
2026-12-02 11:23:33 UTC  CROP  P24 P24_c01.jpg scan_box=1156,2086,1400,2176 size=700x258
2026-12-02 11:25:15 UTC  READINGS  places=19 letters=37 seen_sha256=37386b592be5ba809a39c7b12f76e0ad61e1b8f6791481ae9accf3acbefa91ac
2026-12-02 11:27:35 UTC  APPLY  places=19 changed=9 page_sha256=3e4d7834b7adb31b1cfa7f6cf04429124ae8c02da9ee80c1c9de7d7444e3a7c3 answers_sha256=a724403d806c6bcee9680a3d1240622c1c87d6810978be044122f04380189938 unknown_commands=0
2026-12-02 11:27:35 UTC  DONE  all conditions hold
2026-12-02 12:05:22 UTC  DONE  all conditions hold
```
