# How the run worked: Q111_02_111_009

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q111_02_111_009

Page: cote 111, scan 9. Written by tools/done.py from out/progress.log, 2026-12-02 09:28:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 31 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

31 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 4 |
| open | 12 |

| decided by | places |
|---|---|
| INK | 10 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 8 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 18 |
| low | 3 |
| medium | 10 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 20 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:58:37 UTC  PLACES  places=31 pictures=8 his=0 placed_by_map=32
2026-12-02 08:59:55 UTC  CROP  P01 P01_c01.jpg scan_box=1535,231,1687,283 size=700x239
2026-12-02 08:59:56 UTC  CROP  P02 P02_c01.jpg scan_box=747,368,826,425 size=700x505
2026-12-02 08:59:56 UTC  CROP  P03 P03_c01.jpg scan_box=1128,366,1302,422 size=700x225
2026-12-02 08:59:56 UTC  CROP  P04 P04_c01.jpg scan_box=1388,368,1687,420 size=700x122
2026-12-02 08:59:56 UTC  CROP  P05 P05_c01.jpg scan_box=1363,513,1432,562 size=700x497
2026-12-02 08:59:56 UTC  CROP  P06 P06_c01.jpg scan_box=1019,563,1090,637 size=672x700
2026-12-02 08:59:56 UTC  CROP  P07 P07_c01.jpg scan_box=1079,568,1151,635 size=700x651
2026-12-02 08:59:57 UTC  CROP  P08 P08_c01.jpg scan_box=1405,583,1468,638 size=700x611
2026-12-02 08:59:57 UTC  CROP  P09 P09_c01.jpg scan_box=1265,655,1331,706 size=700x541
2026-12-02 08:59:57 UTC  CROP  P11 P11_c01.jpg scan_box=352,794,570,849 size=700x177
2026-12-02 08:59:57 UTC  CROP  P12 P12_c01.jpg scan_box=610,798,708,850 size=700x371
2026-12-02 08:59:57 UTC  CROP  P13 P13_c01.jpg scan_box=1608,800,1690,856 size=700x478
2026-12-02 08:59:58 UTC  CROP  P15 P15_c01.jpg scan_box=1202,867,1511,929 size=700x140
2026-12-02 08:59:58 UTC  CROP  P16 P16_c01.jpg scan_box=1466,868,1690,932 size=700x200
2026-12-02 08:59:58 UTC  CROP  P17 P17_c01.jpg scan_box=1543,946,1690,1002 size=700x267
2026-12-02 08:59:58 UTC  CROP  P18 P18_c01.jpg scan_box=1187,1087,1334,1135 size=700x229
2026-12-02 08:59:58 UTC  CROP  P19 P19_c01.jpg scan_box=215,1141,407,1205 size=700x233
2026-12-02 08:59:59 UTC  CROP  P20 P20_c01.jpg scan_box=888,1128,1089,1210 size=700x286
2026-12-02 08:59:59 UTC  CROP  P22 P22_c01.jpg scan_box=429,1444,590,1495 size=700x222
2026-12-02 08:59:59 UTC  CROP  P23 P23_c01.jpg scan_box=817,1441,1027,1495 size=700x180
2026-12-02 08:59:59 UTC  CROP  P24 P24_c01.jpg scan_box=932,1588,1109,1639 size=700x202
2026-12-02 08:59:59 UTC  CROP  P25 P25_c01.jpg scan_box=926,1666,1065,1715 size=700x247
2026-12-02 08:59:59 UTC  CROP  P27 P27_c01.jpg scan_box=1546,1663,1690,1717 size=700x262
2026-12-02 09:00:00 UTC  CROP  P28 P28_c01.jpg scan_box=891,1733,1122,1786 size=700x161
2026-12-02 09:00:00 UTC  CROP  P29 P29_c01.jpg scan_box=1149,1737,1466,1786 size=700x108
2026-12-02 09:00:00 UTC  CROP  P31 P31_c01.jpg scan_box=988,1807,1168,1859 size=700x202
2026-12-02 09:00:00 UTC  CROP  P32 P32_c01.jpg scan_box=657,2013,752,2134 size=550x700
2026-12-02 09:00:00 UTC  CROP  P32 P32_c02.jpg scan_box=740,2014,904,2128 size=700x487
2026-12-02 09:00:00 UTC  CROP  P32 P32_c03.jpg scan_box=892,2017,1005,2123 size=700x657
2026-12-02 09:00:01 UTC  CROP  P34 P34_c01.jpg scan_box=12,1200,212,1457 size=545x700 on=page.jpg
2026-12-02 09:01:42 UTC  READINGS  places=31 letters=55 seen_sha256=2be841f761d47dcb3930b5aaf0de37cded5680c540ffc15f387362b5ec6cd868
2026-12-02 09:03:47 UTC  CROP  P18 P18_c02.jpg scan_box=1192,1090,1247,1135 size=700x573
2026-12-02 09:03:47 UTC  CROP  P28 P28_c02.jpg scan_box=891,1736,928,1780 size=589x700
2026-12-02 09:03:47 UTC  CROP  P32 P32_c04.jpg scan_box=665,2091,714,2130 size=700x557
2026-12-02 09:06:05 UTC  APPLY  places=31 changed=8 page_sha256=0aff7e7faa593c9196b065f69c29d0d3a1d4385017a27795c7297cd3f3315acc answers_sha256=c2ef6da8d74ac31e8837873c1f11f305155e1426699ca881ef6c5a7f4ab80b18 unknown_commands=0
2026-12-02 09:06:05 UTC  DONE  all conditions hold
2026-12-02 09:19:53 UTC  APPLY  places=31 changed=8 page_sha256=0aff7e7faa593c9196b065f69c29d0d3a1d4385017a27795c7297cd3f3315acc answers_sha256=3a613cb038fb7736aaf09a9edbf89e4e2b5ca41cfef72bec812b44c7ecdb2c9f unknown_commands=0
2026-12-02 09:19:53 UTC  DONE  all conditions hold
2026-12-02 09:28:57 UTC  DONE  all conditions hold
```
