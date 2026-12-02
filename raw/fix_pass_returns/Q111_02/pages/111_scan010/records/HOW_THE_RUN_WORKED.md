# How the run worked: Q111_02_111_010

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q111_02_111_010

Page: cote 111, scan 10. Written by tools/done.py from out/progress.log, 2026-12-02 09:28:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 6 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 6 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 7 |
| low | 2 |
| medium | 8 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 5 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:06:05 UTC  PLACES  places=17 pictures=8 his=0 placed_by_map=25
2026-12-02 09:06:59 UTC  CROP  P01 P01_c01.jpg scan_box=210,135,248,186 size=522x700
2026-12-02 09:06:59 UTC  CROP  P02 P02_c01.jpg scan_box=273,136,309,187 size=494x700
2026-12-02 09:07:00 UTC  CROP  P03 P03_c01.jpg scan_box=1163,131,1322,190 size=700x260
2026-12-02 09:07:00 UTC  CROP  P04 P04_c01.jpg scan_box=1405,131,1585,191 size=700x233
2026-12-02 09:07:00 UTC  CROP  P05 P05_c01.jpg scan_box=749,424,1043,479 size=700x131
2026-12-02 09:07:00 UTC  CROP  P06 P06_c01.jpg scan_box=1134,494,1244,540 size=700x293
2026-12-02 09:07:00 UTC  CROP  P07 P07_c01.jpg scan_box=659,724,1176,773 size=700x66
2026-12-02 09:07:00 UTC  CROP  P12 P12_c01.jpg scan_box=1540,1119,1688,1173 size=700x255
2026-12-02 09:07:01 UTC  CROP  P13 P13_c01.jpg scan_box=1526,1265,1627,1324 size=700x409
2026-12-02 09:07:01 UTC  CROP  P14 P14_c01.jpg scan_box=1583,1340,1687,1391 size=700x343
2026-12-02 09:07:01 UTC  CROP  P15 P15_c01.jpg scan_box=1536,1410,1657,1476 size=700x382
2026-12-02 09:07:01 UTC  CROP  P17 P17_c01.jpg scan_box=1186,1551,1399,1608 size=700x187
2026-12-02 09:07:01 UTC  CROP  P18 P18_c01.jpg scan_box=1540,1550,1656,1610 size=700x362
2026-12-02 09:07:01 UTC  CROP  P21 P21_c01.jpg scan_box=546,1691,606,1742 size=700x595
2026-12-02 09:07:01 UTC  CROP  P22 P22_c01.jpg scan_box=214,1810,400,1902 size=700x346
2026-12-02 09:07:02 UTC  CROP  P23 P23_c01.jpg scan_box=1520,1842,1688,1896 size=700x225
2026-12-02 09:08:28 UTC  READINGS  places=17 letters=29 seen_sha256=8c255b54e779df124c652c4cf96eb2e904ef0483e3268711b5dfe4b2409f0432
2026-12-02 09:09:20 UTC  CROP  P03 P03_c02.jpg scan_box=1187,134,1239,185 size=700x687
2026-12-02 09:09:20 UTC  CROP  P17 P17_c02.jpg scan_box=1329,1561,1385,1605 size=700x550
2026-12-02 09:09:20 UTC  CROP  P21 P21_c02.jpg scan_box=552,1697,587,1737 size=612x700
2026-12-02 09:10:50 UTC  APPLY  places=17 changed=11 page_sha256=2b28ee257b1aa42cb0c0dcaba9ef1ab3fe100c41596219e3d1bce0d7b49392ba answers_sha256=1aab4655e7eee443d537e659f6a5611cd7b9c598d5be9895d4687c8755d0153e unknown_commands=0
2026-12-02 09:10:50 UTC  DONE  all conditions hold
2026-12-02 09:19:53 UTC  APPLY  places=17 changed=11 page_sha256=2b28ee257b1aa42cb0c0dcaba9ef1ab3fe100c41596219e3d1bce0d7b49392ba answers_sha256=f7a3802728240c142c3370bb9b387f812bba7fcd103339e2d52b391a0474e168 unknown_commands=0
2026-12-02 09:19:53 UTC  DONE  all conditions hold
2026-12-02 09:28:58 UTC  DONE  all conditions hold
```
