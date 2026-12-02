# How the run worked: P78_12_78_061

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P78_12_78_061

Page: cote 78, scan 61. Written by tools/done.py from out/progress.log, 2026-12-02 08:29:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 2 |
| open | 11 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 5 |
| low | 7 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| changed, without a close-up | 2 |
| kept, on a close-up | 8 |
| kept, without a close-up | 1 |

Changed without a close-up: X03 (none (G01 x0.88)), X04 (none (G03 x0.78)).

## The log

```
2026-12-01 18:46:10 UTC  PLACES  places=20 pictures=5 his=0 placed_by_map=36
2026-12-02 07:58:33 UTC  CROP  P01 P01_c01.jpg scan_box=682,60,777,143 size=700x612
2026-12-02 07:58:33 UTC  CROP  P03 P03_c01.jpg scan_box=209,140,495,233 size=700x228
2026-12-02 07:58:33 UTC  CROP  P03 P03_c02.jpg scan_box=523,137,644,230 size=700x538
2026-12-02 07:58:33 UTC  CROP  P04 P04_c01.jpg scan_box=815,134,945,226 size=700x495
2026-12-02 07:58:34 UTC  CROP  P09 P09_c01.jpg scan_box=1277,329,1417,443 size=700x570
2026-12-02 07:58:34 UTC  CROP  P09 P09_c02.jpg scan_box=1406,335,1662,448 size=700x309
2026-12-02 07:58:34 UTC  CROP  P11 P11_c01.jpg scan_box=732,513,838,587 size=700x489 on=G02
2026-12-02 07:58:34 UTC  CROP  P12 P12_c01.jpg scan_box=219,617,549,723 size=700x225
2026-12-02 07:58:34 UTC  CROP  P16 P16_c01.jpg scan_box=1122,673,1386,793 size=700x318
2026-12-02 07:58:34 UTC  CROP  P17 P17_c01.jpg scan_box=181,821,819,967 size=700x160
2026-12-02 07:58:34 UTC  CROP  P20 P20_c01.jpg scan_box=721,957,864,1063 size=700x519
2026-12-02 07:58:35 UTC  CROP  P21 P21_c01.jpg scan_box=174,1067,318,1213 size=690x700
2026-12-02 07:58:35 UTC  CROP  P23 P23_c01.jpg scan_box=1343,1090,1637,1266 size=700x419
2026-12-02 07:58:35 UTC  CROP  P24 P24_c01.jpg scan_box=658,1315,773,1397 size=700x499
2026-12-02 07:58:35 UTC  CROP  P25 P25_c01.jpg scan_box=352,1435,559,1531 size=700x325
2026-12-02 07:58:35 UTC  CROP  P26 P26_c01.jpg scan_box=234,1527,613,1637 size=700x203 on=G04
2026-12-02 07:58:35 UTC  CROP  P26 P26_c02.jpg scan_box=505,1564,922,1650 size=700x144 on=G04
2026-12-02 07:58:35 UTC  CROP  P27 P27_c01.jpg scan_box=1070,1529,1406,1617 size=700x183 on=G04
2026-12-02 07:58:35 UTC  CROP  P29 P29_c01.jpg scan_box=533,1642,974,1754 size=700x178
2026-12-02 07:58:36 UTC  CROP  P30 P30_c01.jpg scan_box=464,1772,840,1875 size=700x192
2026-12-02 07:58:36 UTC  CROP  P30 P30_c02.jpg scan_box=846,1768,1305,1877 size=700x166
2026-12-02 07:58:36 UTC  CROP  P33 P33_c01.jpg scan_box=223,2045,734,2162 size=700x160
2026-12-02 07:58:36 UTC  CROP  P35 P35_c01.jpg scan_box=1280,2064,1650,2174 size=700x208
2026-12-02 07:58:36 UTC  CROP  P35 P35_c02.jpg scan_box=250,2174,835,2254 size=700x96
2026-12-02 08:00:51 UTC  READINGS  places=20 letters=38 seen_sha256=edf00c7f851afa326fc6bcb335b1f306e5c11a92a231270ab690dc82e31a9b08
2026-12-02 08:05:06 UTC  APPLY  places=20 changed=15 page_sha256=a46f6d1520a32fba57218363f791c7f14d749fd616c30798afc2c57e53a3f58e answers_sha256=1b33af41dda26800c062707ef0c5fdb753707a101c549386e1e50a0f45f8acaf unknown_commands=0
2026-12-02 08:05:06 UTC  DONE-NOT-YET  2 missing
2026-12-02 08:06:09 UTC  CROP  P07 P07_c01.jpg scan_box=221,326,338,437 size=700x664 on=G01
2026-12-02 08:06:09 UTC  CROP  P14 P14_c01.jpg scan_box=237,733,369,836 size=700x546 on=G02
2026-12-02 08:06:35 UTC  APPLY  places=20 changed=15 page_sha256=a46f6d1520a32fba57218363f791c7f14d749fd616c30798afc2c57e53a3f58e answers_sha256=1b33af41dda26800c062707ef0c5fdb753707a101c549386e1e50a0f45f8acaf unknown_commands=0
2026-12-02 08:06:35 UTC  DONE  all conditions hold
2026-12-02 08:26:37 UTC  APPLY  places=20 changed=15 page_sha256=a46f6d1520a32fba57218363f791c7f14d749fd616c30798afc2c57e53a3f58e answers_sha256=c7caf62e543dffa339b3c2d2e7a24fb98bbf0d43a6879fea046b2a779868d934 unknown_commands=0
2026-12-02 08:26:38 UTC  DONE  all conditions hold
2026-12-02 08:29:40 UTC  DONE  all conditions hold
```
