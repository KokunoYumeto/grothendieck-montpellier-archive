# How the run worked: Q156x5s_01_156-5_005

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x5s_01_156-5_005

Page: cote 156-5, scan 5. Written by tools/done.py from out/progress.log, 2026-12-02 16:02:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 6 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 7 |
| low | 4 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:51:35 UTC  PLACES  places=14 pictures=6 his=0 placed_by_map=20
2026-12-02 15:53:12 UTC  CROP  P01 P01_c01.jpg scan_box=326,116,748,196 size=700x133
2026-12-02 15:53:13 UTC  CROP  P03 P03_c01.jpg scan_box=1155,169,1293,232 size=700x320
2026-12-02 15:53:13 UTC  CROP  P06 P06_c01.jpg scan_box=1193,789,1363,848 size=700x243
2026-12-02 15:53:13 UTC  CROP  P09 P09_c01.jpg scan_box=327,1267,458,1349 size=700x438
2026-12-02 15:53:13 UTC  CROP  P11 P11_c01.jpg scan_box=806,1478,906,1554 size=700x532
2026-12-02 15:53:13 UTC  CROP  P13 P13_c01.jpg scan_box=1215,1723,1314,1779 size=700x396
2026-12-02 15:53:13 UTC  CROP  P14 P14_c01.jpg scan_box=1308,1706,1656,1782 size=700x153
2026-12-02 15:53:14 UTC  CROP  P15 P15_c01.jpg scan_box=1410,1759,1579,1831 size=700x298
2026-12-02 15:53:14 UTC  CROP  P16 P16_c01.jpg scan_box=767,1863,864,1939 size=700x548
2026-12-02 15:53:14 UTC  CROP  P17 P17_c01.jpg scan_box=1023,1878,1149,1942 size=700x356
2026-12-02 15:53:14 UTC  CROP  P18 P18_c01.jpg scan_box=1195,1828,1573,1932 size=700x193
2026-12-02 15:53:14 UTC  CROP  P19 P19_c01.jpg scan_box=638,2016,727,2111 size=656x700
2026-12-02 15:53:14 UTC  CROP  P19 P19_c02.jpg scan_box=1364,1969,1568,2067 size=700x336
2026-12-02 15:53:15 UTC  CROP  P21 P21_c01.jpg scan_box=207,274,853,889 size=700x666 on=page.jpg
2026-12-02 15:53:15 UTC  CROP  P21 P21_c02.jpg scan_box=15,478,486,1064 size=563x700 on=page.jpg
2026-12-02 15:53:15 UTC  CROP  P22 P22_c01.jpg scan_box=7,920,430,1574 size=453x700 on=page.jpg
2026-12-02 15:55:56 UTC  READINGS  places=14 letters=20 seen_sha256=130e49ea0e96fb018011fbf321564988de41f101b7087c2cefd107d05d23aaed
2026-12-02 15:58:49 UTC  CROP  X01 X01_c01.jpg scan_box=1065,105,1265,184 size=700x276 on=G01
2026-12-02 15:58:49 UTC  CROP  X05 X05_c01.jpg scan_box=623,1829,846,1907 size=700x245 on=G04
2026-12-02 16:00:13 UTC  APPLY  places=14 changed=15 page_sha256=7872f2ee65f16a416036c8086c19fea3f5a96225e707a23792f4205ca6e5f575 answers_sha256=9a9c15f60098f72248114bd32655c86f3cd92298950210552709167625691047 unknown_commands=1
2026-12-02 16:00:13 UTC  DONE-NOT-YET  3 missing
2026-12-02 16:00:36 UTC  CROP  X02 X02_c01.jpg scan_box=1480,162,1641,228 size=700x287 on=G01
2026-12-02 16:00:36 UTC  CROP  X03 X03_c01.jpg scan_box=1006,612,1143,673 size=700x312 on=G01
2026-12-02 16:00:36 UTC  CROP  X04 X04_c01.jpg scan_box=436,2275,610,2329 size=700x217 on=G05
2026-12-02 16:02:21 UTC  APPLY  places=14 changed=15 page_sha256=7872f2ee65f16a416036c8086c19fea3f5a96225e707a23792f4205ca6e5f575 answers_sha256=9a9c15f60098f72248114bd32655c86f3cd92298950210552709167625691047 unknown_commands=1
2026-12-02 16:02:21 UTC  DONE  all conditions hold
```
