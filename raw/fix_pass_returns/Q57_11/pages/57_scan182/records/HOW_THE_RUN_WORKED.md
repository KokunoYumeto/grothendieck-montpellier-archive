# How the run worked: Q57_11_57_182

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_11_57_182

Page: cote 57, scan 182. Written by tools/done.py from out/progress.log, 2026-12-03 14:45:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 16 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 14 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:35:13 UTC  PLACES  places=20 pictures=4 his=0 placed_by_map=28
2026-12-03 14:36:40 UTC  CROP  P01 P01_c01.jpg scan_box=782,71,864,129 size=700x495
2026-12-03 14:36:40 UTC  CROP  P02 P02_c01.jpg scan_box=1018,76,1227,140 size=700x214
2026-12-03 14:36:40 UTC  CROP  P03 P03_c01.jpg scan_box=1267,73,1612,150 size=700x156
2026-12-03 14:36:40 UTC  CROP  P05 P05_c01.jpg scan_box=1337,272,1449,362 size=700x562
2026-12-03 14:36:41 UTC  CROP  P06 P06_c01.jpg scan_box=357,398,547,472 size=700x273
2026-12-03 14:36:41 UTC  CROP  P08 P08_c01.jpg scan_box=801,391,964,492 size=700x434
2026-12-03 14:36:41 UTC  CROP  P09 P09_c01.jpg scan_box=952,392,1531,492 size=700x121
2026-12-03 14:36:41 UTC  CROP  P10 P10_c01.jpg scan_box=1455,503,1639,581 size=700x297
2026-12-03 14:36:41 UTC  CROP  P11 P11_c01.jpg scan_box=613,613,805,700 size=700x317
2026-12-03 14:36:41 UTC  CROP  P13 P13_c01.jpg scan_box=604,920,797,997 size=700x279
2026-12-03 14:36:41 UTC  CROP  P14 P14_c01.jpg scan_box=916,913,1123,990 size=700x260
2026-12-03 14:36:42 UTC  CROP  P16 P16_c01.jpg scan_box=726,1049,962,1165 size=700x344
2026-12-03 14:36:42 UTC  CROP  P18 P18_c01.jpg scan_box=1346,1103,1708,1189 size=700x166
2026-12-03 14:36:42 UTC  CROP  P20 P20_c01.jpg scan_box=673,1614,926,1719 size=700x291
2026-12-03 14:36:42 UTC  CROP  P20 P20_c02.jpg scan_box=932,1612,1136,1709 size=700x333
2026-12-03 14:36:42 UTC  CROP  P22 P22_c01.jpg scan_box=753,1731,983,1803 size=700x219
2026-12-03 14:36:42 UTC  CROP  P23 P23_c01.jpg scan_box=1142,1820,1241,1882 size=700x438
2026-12-03 14:36:43 UTC  CROP  P24 P24_c01.jpg scan_box=589,1912,1225,1984 size=700x79
2026-12-03 14:36:43 UTC  CROP  P26 P26_c01.jpg scan_box=1015,2033,1204,2131 size=700x363
2026-12-03 14:36:43 UTC  CROP  P27 P27_c01.jpg scan_box=745,2123,960,2203 size=700x260
2026-12-03 14:36:43 UTC  CROP  P28 P28_c01.jpg scan_box=1081,2111,1537,2208 size=700x149
2026-12-03 14:38:28 UTC  CROP  P27 P27_c02.jpg scan_box=543,2126,726,2191 size=700x249
2026-12-03 14:38:28 UTC  CROP  P20 P20_c03.jpg scan_box=859,785,911,834 size=700x660 on=G02
2026-12-03 14:38:29 UTC  CROP  P11 P11_c02.jpg scan_box=1121,615,1258,681 size=700x337
2026-12-03 14:39:18 UTC  READINGS  places=20 letters=40 seen_sha256=76466f6105d71689e86cf072a52a1a64da12d02e5fc9d75420835791a0d58207
2026-12-03 14:42:30 UTC  APPLY  places=20 changed=6 page_sha256=e75c44e098affcba63c58b5a73eb8af5e0793aa0ced8e741c9df2a57f3c9681d answers_sha256=1cd04b94e3f195c94e44b556952220a8ebabb70ec7f1f27c4364b170334f9c36 unknown_commands=0
2026-12-03 14:42:31 UTC  DONE  all conditions hold
2026-12-03 14:45:17 UTC  DONE  all conditions hold
```
