# How the run worked: Q18_06_18_025

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q18_06_18_025

Page: cote 18, scan 25. Written by tools/done.py from out/progress.log, 2026-12-02 12:04:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 3 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |
| medium | 8 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 8 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:29:42 UTC  PLACES  places=19 pictures=6 his=0 placed_by_map=19
2026-12-02 11:32:14 UTC  CROP  P01 P01_c01.jpg scan_box=1130,97,1246,205 size=700x652
2026-12-02 11:32:15 UTC  CROP  P04 P04_c01.jpg scan_box=264,204,473,289 size=700x285
2026-12-02 11:32:15 UTC  CROP  P05 P05_c01.jpg scan_box=208,359,461,471 size=700x310
2026-12-02 11:32:15 UTC  CROP  P05 P05_c02.jpg scan_box=567,358,885,466 size=700x238
2026-12-02 11:32:15 UTC  CROP  P06 P06_c01.jpg scan_box=384,459,660,548 size=700x226
2026-12-02 11:32:15 UTC  CROP  P06 P06_c02.jpg scan_box=665,456,908,542 size=700x248
2026-12-02 11:32:15 UTC  CROP  P07 P07_c01.jpg scan_box=1120,452,1326,529 size=700x262
2026-12-02 11:32:16 UTC  CROP  P08 P08_c01.jpg scan_box=1241,448,1573,534 size=700x181
2026-12-02 11:32:16 UTC  CROP  P09 P09_c01.jpg scan_box=643,513,1086,615 size=700x161
2026-12-02 11:32:16 UTC  CROP  P10 P10_c01.jpg scan_box=1079,521,1471,654 size=700x238
2026-12-02 11:32:16 UTC  CROP  P11 P11_c01.jpg scan_box=421,607,925,687 size=700x111
2026-12-02 11:32:16 UTC  CROP  P12 P12_c01.jpg scan_box=535,676,719,749 size=700x278
2026-12-02 11:33:08 UTC  CROP  P13 P13_c01.jpg scan_box=935,755,1210,861 size=700x270
2026-12-02 11:33:09 UTC  CROP  P13 P13_c02.jpg scan_box=466,838,919,980 size=700x219
2026-12-02 11:33:09 UTC  CROP  P14 P14_c01.jpg scan_box=542,962,856,1072 size=700x245
2026-12-02 11:33:09 UTC  CROP  P15 P15_c01.jpg scan_box=1224,940,1528,1019 size=700x182
2026-12-02 11:33:09 UTC  CROP  P16 P16_c01.jpg scan_box=634,1041,1166,1143 size=700x134
2026-12-02 11:33:09 UTC  CROP  P17 P17_c01.jpg scan_box=677,1141,961,1232 size=700x224
2026-12-02 11:33:09 UTC  CROP  P17 P17_c02.jpg scan_box=1086,1114,1520,1208 size=700x152
2026-12-02 11:33:09 UTC  CROP  P17 P17_c03.jpg scan_box=1084,1203,1659,1289 size=700x105
2026-12-02 11:33:10 UTC  CROP  P18 P18_c01.jpg scan_box=220,1266,344,1356 size=700x508
2026-12-02 11:33:10 UTC  CROP  P18 P18_c02.jpg scan_box=541,1223,756,1316 size=700x303
2026-12-02 11:33:10 UTC  CROP  P18 P18_c03.jpg scan_box=565,1604,755,1702 size=700x361
2026-12-02 11:33:10 UTC  CROP  P18 P18_c04.jpg scan_box=858,1521,1092,1608 size=700x260
2026-12-02 11:33:10 UTC  CROP  P19 P19_c01.jpg scan_box=822,1870,1234,1975 size=700x178
2026-12-02 11:33:11 UTC  CROP  P20 P20_c01.jpg scan_box=1342,1496,1653,1911 size=525x700
2026-12-02 11:34:16 UTC  CROP  P18 P18_c05.jpg scan_box=224,1529,447,1633 size=700x326
2026-12-02 11:34:17 UTC  CROP  P20 P20_c02.jpg scan_box=1405,1494,1671,1897 size=462x700 on=page.jpg
2026-12-02 11:36:11 UTC  READINGS  places=19 letters=38 seen_sha256=e54bb275ca0c93c26cf24ed6b109229f9f08f2ef2b54326c2ad9bc8ac79608d6
2026-12-02 11:42:07 UTC  APPLY  places=19 changed=10 page_sha256=ceb1fa62210e454c29b719d6d9f8a00d40e8fc404d2755de983cfb3d9a3b90ee answers_sha256=0ed63886383d6344e61c23eb207f71c241bcc4a8ca2082f9203711e648aa1031 unknown_commands=0
2026-12-02 11:42:07 UTC  DONE  all conditions hold
2026-12-02 12:04:50 UTC  DONE  all conditions hold
```
