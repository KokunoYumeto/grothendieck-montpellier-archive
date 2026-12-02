# How the run worked: Q43_03_43_081

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q43_03_43_081

Page: cote 43, scan 81. Written by tools/done.py from out/progress.log, 2026-12-02 09:49:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 10 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| SKELETON | 7 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 12 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| changed, without a close-up | 1 |
| kept, on a close-up | 3 |

Changed without a close-up: P02 (none (G01 x0.89)).

## The log

```
2026-12-02 09:36:33 UTC  PLACES  places=17 pictures=6 his=0 placed_by_map=15
2026-12-02 09:38:03 UTC  CROP  P01 P01_c01.jpg scan_box=164,31,248,118 size=676x700
2026-12-02 09:38:04 UTC  CROP  P03 P03_c01.jpg scan_box=605,16,740,105 size=700x461
2026-12-02 09:38:04 UTC  CROP  P04 P04_c01.jpg scan_box=870,25,1643,80 size=700x50
2026-12-02 09:38:04 UTC  CROP  P05 P05_c01.jpg scan_box=1217,62,1644,121 size=700x97
2026-12-02 09:38:04 UTC  CROP  P06 P06_c01.jpg scan_box=249,129,354,226 size=700x647
2026-12-02 09:38:04 UTC  CROP  P06 P06_c02.jpg scan_box=478,241,692,389 size=700x484
2026-12-02 09:38:04 UTC  CROP  P06 P06_c03.jpg scan_box=1317,114,1442,216 size=700x571
2026-12-02 09:38:05 UTC  CROP  P07 P07_c01.jpg scan_box=397,441,495,565 size=553x700
2026-12-02 09:38:05 UTC  CROP  P08 P08_c01.jpg scan_box=909,435,1429,507 size=700x97
2026-12-02 09:38:05 UTC  CROP  P09 P09_c01.jpg scan_box=659,585,838,701 size=700x454
2026-12-02 09:38:05 UTC  CROP  P09 P09_c02.jpg scan_box=1174,607,1401,733 size=700x389
2026-12-02 09:38:05 UTC  CROP  P09 P09_c03.jpg scan_box=1017,909,1190,1022 size=700x457
2026-12-02 09:38:06 UTC  CROP  P10 P10_c01.jpg scan_box=1070,1314,1345,1511 size=700x501
2026-12-02 09:38:06 UTC  CROP  P10 P10_c02.jpg scan_box=889,1519,1190,1692 size=700x402
2026-12-02 09:38:06 UTC  CROP  P10 P10_c03.jpg scan_box=736,1097,1021,1234 size=700x336
2026-12-02 09:38:06 UTC  CROP  P11 P11_c01.jpg scan_box=114,1131,374,1211 size=700x215 on=G04
2026-12-02 09:38:06 UTC  CROP  P12 P12_c01.jpg scan_box=64,1482,370,1573 size=700x208
2026-12-02 09:38:07 UTC  CROP  P13 P13_c01.jpg scan_box=1106,1791,1274,1924 size=700x554
2026-12-02 09:38:07 UTC  CROP  P13 P13_c02.jpg scan_box=807,1795,1049,1993 size=700x573
2026-12-02 09:38:07 UTC  CROP  P14 P14_c01.jpg scan_box=899,1986,1003,2087 size=700x680
2026-12-02 09:38:07 UTC  CROP  P15 P15_c01.jpg scan_box=872,2069,1090,2135 size=700x212
2026-12-02 09:38:07 UTC  CROP  P16 P16_c01.jpg scan_box=1356,906,1664,984 size=700x177 on=G03
2026-12-02 09:38:08 UTC  CROP  P17 P17_c01.jpg scan_box=1362,1101,1666,1373 size=700x626 on=G04
2026-12-02 09:39:24 UTC  READINGS  places=17 letters=30 seen_sha256=dae1f2d586641c0485bcc3ccd2bd6e0038496bc5564e5ad5c9243bfc8fbe3730
2026-12-02 09:41:14 UTC  CROP  P06 P06_c04.jpg scan_box=1311,55,1473,202 size=700x635
2026-12-02 09:44:56 UTC  APPLY  places=17 changed=14 page_sha256=f4a1c5d61dcb833b203b19ee081a6eda8d383fd700fc41a340f6159b1f506192 answers_sha256=03c37eff1ecd99d8ebeffde2328f6717b0891d7b987f8dc393342edccd7f8955 unknown_commands=0
2026-12-02 09:44:56 UTC  DONE  all conditions hold
2026-12-02 09:49:34 UTC  DONE  all conditions hold
```
