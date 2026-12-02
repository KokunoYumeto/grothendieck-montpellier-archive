# How the run worked: Q84_17_84_122

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q84_17_84_122

Page: cote 84, scan 122. Written by tools/done.py from out/progress.log, 2026-12-02 12:00:09 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 6 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 7 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 15 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 9 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:41:31 UTC  PLACES  places=20 pictures=5 his=0 placed_by_map=25
2026-12-02 11:43:39 UTC  CROP  P02 P02_c01.jpg scan_box=965,149,1337,270 size=700x228
2026-12-02 11:43:40 UTC  CROP  P04 P04_c01.jpg scan_box=677,286,769,349 size=700x479
2026-12-02 11:43:40 UTC  CROP  P05 P05_c01.jpg scan_box=1056,276,1320,351 size=700x199
2026-12-02 11:43:40 UTC  CROP  P06 P06_c01.jpg scan_box=468,382,1070,496 size=700x133
2026-12-02 11:43:40 UTC  CROP  P07 P07_c01.jpg scan_box=501,540,586,626 size=692x700
2026-12-02 11:43:40 UTC  CROP  P08 P08_c01.jpg scan_box=611,542,711,620 size=700x546
2026-12-02 11:43:40 UTC  CROP  P09 P09_c01.jpg scan_box=797,528,1137,618 size=700x185
2026-12-02 11:43:41 UTC  CROP  P11 P11_c01.jpg scan_box=854,629,1153,900 size=700x634 on=G03
2026-12-02 11:43:41 UTC  CROP  P11 P11_c02.jpg scan_box=1326,706,1489,777 size=700x305
2026-12-02 11:43:41 UTC  CROP  P12 P12_c01.jpg scan_box=450,914,543,985 size=700x534 on=G03
2026-12-02 11:43:41 UTC  CROP  P13 P13_c01.jpg scan_box=864,985,1180,1057 size=700x159
2026-12-02 11:43:41 UTC  CROP  P14 P14_c01.jpg scan_box=694,1163,932,1229 size=700x194
2026-12-02 11:43:41 UTC  CROP  P14 P14_c02.jpg scan_box=1110,1135,1389,1209 size=700x186
2026-12-02 11:43:42 UTC  CROP  P15 P15_c01.jpg scan_box=224,1279,352,1382 size=700x563
2026-12-02 11:43:42 UTC  CROP  P16 P16_c01.jpg scan_box=1070,1247,1600,1338 size=700x120
2026-12-02 11:43:42 UTC  CROP  P17 P17_c01.jpg scan_box=523,1405,660,1478 size=700x373
2026-12-02 11:43:42 UTC  CROP  P18 P18_c01.jpg scan_box=1378,1342,1478,1408 size=700x462
2026-12-02 11:43:42 UTC  CROP  P20 P20_c01.jpg scan_box=831,1436,1110,1526 size=700x226
2026-12-02 11:43:43 UTC  CROP  P21 P21_c01.jpg scan_box=823,1480,1133,1703 size=700x504
2026-12-02 11:43:43 UTC  CROP  P21 P21_c02.jpg scan_box=495,1669,864,1920 size=700x476
2026-12-02 11:43:43 UTC  CROP  P21 P21_c03.jpg scan_box=752,1667,1109,1838 size=700x335
2026-12-02 11:43:43 UTC  CROP  P27 P27_c01.jpg scan_box=1379,1548,1657,1642 size=700x237 on=G05
2026-12-02 11:45:40 UTC  READINGS  places=20 letters=38 seen_sha256=ed2a0759171a11159ac7c792ee619778a02a44a0578172580719ff9806f321bc
2026-12-02 11:47:01 UTC  CROP  P21 P21_c04.jpg scan_box=880,1488,1040,1578 size=700x394
2026-12-02 11:47:01 UTC  CROP  P21 P21_c05.jpg scan_box=687,1700,837,1771 size=700x331
2026-12-02 11:49:20 UTC  APPLY  places=20 changed=9 page_sha256=dcb6abe43023a443f12df060c58d6aca1df6ea8da5a52dc3f33d41aad8a839eb answers_sha256=341701cc6d89926e2435faa06f809fcdc94440712e613c3acae409ac645014d8 unknown_commands=0
2026-12-02 11:49:21 UTC  DONE  all conditions hold
2026-12-02 11:59:21 UTC  APPLY  places=20 changed=9 page_sha256=2a28b24fa532d1f9f7b9b00c29da064874ad486cf04b34fa237e6a5957eedb68 answers_sha256=057960b7dc7d56f2b44db1f86e4c28f5ba8fc3f5420776e7e804ccd31341f17a unknown_commands=0
2026-12-02 11:59:21 UTC  DONE  all conditions hold
2026-12-02 12:00:09 UTC  DONE  all conditions hold
```
