# How the run worked: Q57_05_57_044

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_05_57_044

Page: cote 57, scan 44. Written by tools/done.py from out/progress.log, 2026-12-03 15:02:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 7 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:56:13 UTC  PLACES  places=13 pictures=6 his=0 placed_by_map=20
2026-12-03 14:57:03 UTC  CROP  P01 P01_c01.jpg scan_box=685,60,1235,157 size=700x123
2026-12-03 14:57:04 UTC  CROP  P03 P03_c01.jpg scan_box=334,402,519,493 size=700x344
2026-12-03 14:57:04 UTC  CROP  P04 P04_c01.jpg scan_box=670,411,843,483 size=700x291
2026-12-03 14:57:05 UTC  CROP  P08 P08_c01.jpg scan_box=409,1223,864,1301 size=700x120
2026-12-03 14:57:05 UTC  CROP  P09 P09_c01.jpg scan_box=1069,1220,1316,1296 size=700x215
2026-12-03 14:57:05 UTC  CROP  P11 P11_c01.jpg scan_box=425,1656,820,1728 size=700x128
2026-12-03 14:57:06 UTC  CROP  P12 P12_c01.jpg scan_box=714,1656,982,1720 size=700x167
2026-12-03 14:57:07 UTC  CROP  P13 P13_c01.jpg scan_box=581,1704,841,1815 size=700x299
2026-12-03 14:57:07 UTC  CROP  P14 P14_c01.jpg scan_box=1280,1697,1525,1754 size=700x163
2026-12-03 14:57:08 UTC  CROP  P15 P15_c01.jpg scan_box=633,1823,824,1889 size=700x242
2026-12-03 14:57:08 UTC  CROP  P16 P16_c01.jpg scan_box=1225,1844,1634,1941 size=700x166
2026-12-03 14:57:09 UTC  CROP  P16 P16_c02.jpg scan_box=463,1929,990,2014 size=700x113 on=G06
2026-12-03 14:57:09 UTC  CROP  P18 P18_c01.jpg scan_box=950,1942,1156,2052 size=700x374
2026-12-03 14:57:10 UTC  CROP  P19 P19_c01.jpg scan_box=1357,1964,1525,2028 size=700x267
2026-12-03 14:58:09 UTC  READINGS  places=13 letters=26 seen_sha256=2eebe8d805a6a7f5fd7219dec3d9ae725cffa61b32fe3038902ca02e922b5064
2026-12-03 14:59:12 UTC  CROP  P13 P13_c02.jpg scan_box=1291,1659,1622,1719 size=700x127
2026-12-03 14:59:12 UTC  CROP  X01 X01_c01.jpg scan_box=1171,2040,1268,2106 size=700x476 on=G06
2026-12-03 15:02:15 UTC  APPLY  places=13 changed=7 page_sha256=7350d25f4401d9da1c7d3a71328c2e99aaa2ee2d13ca19362e8707a98c9454d4 answers_sha256=936b875c6842380d6858041191d09b42caed5ba05499897dbf5de91e16540776 unknown_commands=0
2026-12-03 15:02:15 UTC  DONE  all conditions hold
```
