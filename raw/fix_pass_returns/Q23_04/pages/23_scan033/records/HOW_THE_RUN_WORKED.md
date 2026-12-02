# How the run worked: Q23_04_23_033

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q23_04_23_033

Page: cote 23, scan 33. Written by tools/done.py from out/progress.log, 2026-12-02 09:47:14 UTC.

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
| a letter | 8 |
| mine | 10 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 2 |
| SKELETON | 7 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 16 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 9 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:02:34 UTC  PLACES  places=22 pictures=3 his=0 placed_by_map=30
2026-12-02 09:04:25 UTC  CROP  P03 P03_c01.jpg scan_box=762,99,1034,166 size=700x172
2026-12-02 09:04:25 UTC  CROP  P04 P04_c01.jpg scan_box=1302,99,1395,170 size=700x534
2026-12-02 09:04:25 UTC  CROP  P05 P05_c01.jpg scan_box=1508,104,1679,181 size=700x315
2026-12-02 09:04:26 UTC  CROP  P06 P06_c01.jpg scan_box=1625,111,1723,187 size=700x543
2026-12-02 09:04:26 UTC  CROP  P07 P07_c01.jpg scan_box=270,185,387,265 size=700x479
2026-12-02 09:04:26 UTC  CROP  P10 P10_c01.jpg scan_box=794,479,1219,582 size=700x170
2026-12-02 09:04:26 UTC  CROP  P11 P11_c01.jpg scan_box=1330,467,1580,564 size=700x272
2026-12-02 09:04:26 UTC  CROP  P12 P12_c01.jpg scan_box=630,613,859,683 size=700x214
2026-12-02 09:04:27 UTC  CROP  P14 P14_c01.jpg scan_box=925,699,1168,775 size=700x219
2026-12-02 09:04:27 UTC  CROP  P16 P16_c01.jpg scan_box=631,1009,729,1076 size=700x479
2026-12-02 09:04:27 UTC  CROP  P19 P19_c01.jpg scan_box=1282,973,1541,1058 size=700x230
2026-12-02 09:04:27 UTC  CROP  P20 P20_c01.jpg scan_box=1530,975,1667,1045 size=700x358
2026-12-02 09:04:27 UTC  CROP  P21 P21_c01.jpg scan_box=650,1124,744,1194 size=700x521
2026-12-02 09:04:28 UTC  CROP  P24 P24_c01.jpg scan_box=1102,1260,1204,1331 size=700x487
2026-12-02 09:04:28 UTC  CROP  P26 P26_c01.jpg scan_box=1483,1212,1719,1303 size=700x270 on=G02
2026-12-02 09:04:28 UTC  CROP  P27 P27_c01.jpg scan_box=1125,1310,1404,1430 size=700x301
2026-12-02 09:04:28 UTC  CROP  P29 P29_c01.jpg scan_box=638,1683,963,1783 size=700x215
2026-12-02 09:04:28 UTC  CROP  P30 P30_c01.jpg scan_box=779,1742,1110,1887 size=700x307
2026-12-02 09:04:28 UTC  CROP  P31 P31_c01.jpg scan_box=129,1356,515,1478 size=700x221 on=G03
2026-12-02 09:04:29 UTC  CROP  P31 P31_c02.jpg scan_box=120,1535,419,1841 size=684x700 on=G03
2026-12-02 09:04:29 UTC  CROP  P31 P31_c03.jpg scan_box=27,2142,183,2230 size=700x395 on=page.jpg
2026-12-02 09:05:34 UTC  CROP  P17 P17_c01.jpg scan_box=927,989,1044,1049 size=700x359
2026-12-02 09:05:34 UTC  CROP  P19 P19_c02.jpg scan_box=1094,964,1306,1051 size=700x287 on=G02
2026-12-02 09:05:34 UTC  CROP  P02 P02_c01.jpg scan_box=449,89,536,147 size=700x467
2026-12-02 09:06:41 UTC  READINGS  places=22 letters=42 seen_sha256=c70310e331a62087b2cafaa6f177bcad83a3003717567053cfb38c9c37ecb3a0
2026-12-02 09:09:41 UTC  CROP  X01 X01_c01.jpg scan_box=1095,973,1294,1047 size=700x260 on=G02
2026-12-02 09:11:19 UTC  APPLY  places=22 changed=13 page_sha256=05f9b7ffc0237d8e7fe45ddf343c5edf7a83803f8fd8b2663d1e28497bd97ef1 answers_sha256=cf216e4301adb6502f8da4168ded848f5524608a1c5b62cc0cddcce97835a772 unknown_commands=0
2026-12-02 09:11:19 UTC  DONE  all conditions hold
2026-12-02 09:47:14 UTC  DONE  all conditions hold
```
