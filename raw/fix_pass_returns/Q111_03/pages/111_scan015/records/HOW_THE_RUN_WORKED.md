# How the run worked: Q111_03_111_015

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q111_03_111_015

Page: cote 111, scan 15. Written by tools/done.py from out/progress.log, 2026-12-02 09:47:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 3 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 12 |
| low | 2 |
| medium | 8 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 13 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:26:15 UTC  PLACES  places=22 pictures=7 his=0 placed_by_map=31
2026-12-02 09:28:16 UTC  CROP  P02 P02_c01.jpg scan_box=797,192,973,259 size=700x266
2026-12-02 09:28:16 UTC  CROP  P03 P03_c01.jpg scan_box=322,325,759,397 size=700x115
2026-12-02 09:28:17 UTC  CROP  P05 P05_c01.jpg scan_box=1208,329,1260,399 size=520x700
2026-12-02 09:28:17 UTC  CROP  P06 P06_c01.jpg scan_box=318,390,583,469 size=700x209
2026-12-02 09:28:17 UTC  CROP  P08 P08_c01.jpg scan_box=1647,482,1681,545 size=378x700
2026-12-02 09:28:17 UTC  CROP  P11 P11_c01.jpg scan_box=1545,631,1678,681 size=700x263
2026-12-02 09:28:17 UTC  CROP  P12 P12_c01.jpg scan_box=290,743,397,826 size=700x543
2026-12-02 09:28:17 UTC  CROP  P15 P15_c01.jpg scan_box=316,918,511,979 size=700x219
2026-12-02 09:28:17 UTC  CROP  P16 P16_c01.jpg scan_box=867,897,953,976 size=700x643
2026-12-02 09:28:18 UTC  CROP  P18 P18_c01.jpg scan_box=518,992,691,1048 size=700x227
2026-12-02 09:28:18 UTC  CROP  P21 P21_c01.jpg scan_box=876,1100,1094,1186 size=700x276
2026-12-02 09:28:18 UTC  CROP  P22 P22_c01.jpg scan_box=984,1204,1056,1259 size=700x535
2026-12-02 09:28:18 UTC  CROP  P23 P23_c01.jpg scan_box=1512,1169,1685,1249 size=700x324
2026-12-02 09:28:18 UTC  CROP  P25 P25_c01.jpg scan_box=505,1248,1052,1295 size=700x60
2026-12-02 09:28:18 UTC  CROP  P25 P25_c02.jpg scan_box=1025,1246,1670,1296 size=700x54
2026-12-02 09:28:19 UTC  CROP  P25 P25_c03.jpg scan_box=477,1328,1040,1399 size=700x88
2026-12-02 09:28:19 UTC  CROP  P25 P25_c04.jpg scan_box=1033,1335,1635,1404 size=700x80
2026-12-02 09:28:19 UTC  CROP  P26 P26_c01.jpg scan_box=1313,1564,1534,1618 size=700x171
2026-12-02 09:28:19 UTC  CROP  P27 P27_c01.jpg scan_box=695,1635,792,1690 size=700x397
2026-12-02 09:28:19 UTC  CROP  P28 P28_c01.jpg scan_box=743,1706,919,1763 size=700x227
2026-12-02 09:28:19 UTC  CROP  P29 P29_c01.jpg scan_box=1394,1705,1627,1756 size=700x153
2026-12-02 09:28:20 UTC  CROP  P30 P30_c01.jpg scan_box=1559,1780,1684,1830 size=700x280
2026-12-02 09:28:20 UTC  CROP  P31 P31_c01.jpg scan_box=1325,1976,1686,2039 size=700x122
2026-12-02 09:28:20 UTC  CROP  P33 P33_c01.jpg scan_box=208,1305,276,1405 size=476x700 on=page.jpg
2026-12-02 09:31:06 UTC  READINGS  places=22 letters=39 seen_sha256=22c1afc870d348991e84a7de97a5fdfe7eb902f11af770d4635893e829cf5ba2
2026-12-02 09:32:36 UTC  CROP  P25 P25_c05.jpg scan_box=496,1336,624,1399 size=700x345
2026-12-02 09:35:26 UTC  APPLY  places=22 changed=9 page_sha256=c38c9203d97322b01d76a002740142b98d564922a5778bce843a142d29636a29 answers_sha256=f0718fa7cb0056e94191d15782e66f38ec4a4d6081972309ff88c31d055594c6 unknown_commands=0
2026-12-02 09:35:27 UTC  DONE  all conditions hold
2026-12-02 09:47:53 UTC  DONE  all conditions hold
```
