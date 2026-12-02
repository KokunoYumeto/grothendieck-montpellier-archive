# How the run worked: Q93_12_93_208

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_12_93_208

Page: cote 93, scan 208. Written by tools/done.py from out/progress.log, 2026-12-02 09:34:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 6 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 5 |
| SKELETON | 5 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 14 |
| low | 1 |
| medium | 9 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 13 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:07:13 UTC  PLACES  places=24 pictures=5 his=0 placed_by_map=27
2026-12-02 09:08:39 UTC  CROP  P01 P01_c01.jpg scan_box=923,56,1034,121 size=700x410
2026-12-02 09:08:39 UTC  CROP  P02 P02_c01.jpg scan_box=1081,66,1167,110 size=700x358
2026-12-02 09:08:39 UTC  CROP  P04 P04_c01.jpg scan_box=403,179,503,249 size=700x490
2026-12-02 09:08:39 UTC  CROP  P04 P04_c02.jpg scan_box=601,169,915,271 size=700x227
2026-12-02 09:08:40 UTC  CROP  P06 P06_c01.jpg scan_box=435,328,785,435 size=700x214
2026-12-02 09:08:40 UTC  CROP  P06 P06_c02.jpg scan_box=823,329,1092,433 size=700x271
2026-12-02 09:08:40 UTC  CROP  P07 P07_c01.jpg scan_box=443,420,827,498 size=700x142
2026-12-02 09:08:40 UTC  CROP  P09 P09_c01.jpg scan_box=1193,420,1444,492 size=700x201
2026-12-02 09:08:40 UTC  CROP  P10 P10_c01.jpg scan_box=266,509,377,581 size=700x454
2026-12-02 09:08:40 UTC  CROP  P11 P11_c01.jpg scan_box=389,518,565,578 size=700x239
2026-12-02 09:08:40 UTC  CROP  P12 P12_c01.jpg scan_box=731,485,1051,567 size=700x179
2026-12-02 09:08:41 UTC  CROP  P12 P12_c02.jpg scan_box=1109,483,1352,575 size=700x265
2026-12-02 09:08:41 UTC  CROP  P13 P13_c01.jpg scan_box=282,578,1058,653 size=700x68
2026-12-02 09:08:41 UTC  CROP  P14 P14_c01.jpg scan_box=260,641,648,733 size=700x166
2026-12-02 09:08:41 UTC  CROP  P14 P14_c02.jpg scan_box=642,635,849,703 size=700x230
2026-12-02 09:08:41 UTC  CROP  P15 P15_c01.jpg scan_box=625,744,718,797 size=700x399
2026-12-02 09:08:41 UTC  CROP  P16 P16_c01.jpg scan_box=1068,775,1308,863 size=700x257
2026-12-02 09:08:42 UTC  CROP  P18 P18_c01.jpg scan_box=288,998,411,1056 size=700x330
2026-12-02 09:08:42 UTC  CROP  P19 P19_c01.jpg scan_box=1028,943,1102,1001 size=700x549
2026-12-02 09:08:42 UTC  CROP  P20 P20_c01.jpg scan_box=1436,946,1567,1001 size=700x294
2026-12-02 09:08:42 UTC  CROP  P21 P21_c01.jpg scan_box=340,1029,567,1138 size=700x336
2026-12-02 09:08:42 UTC  CROP  P21 P21_c02.jpg scan_box=658,1021,897,1121 size=700x293
2026-12-02 09:08:42 UTC  CROP  P22 P22_c01.jpg scan_box=284,1242,626,1325 size=700x170
2026-12-02 09:08:42 UTC  CROP  P23 P23_c01.jpg scan_box=619,1287,1328,1400 size=700x112
2026-12-02 09:08:43 UTC  CROP  P24 P24_c01.jpg scan_box=754,1455,967,1548 size=700x306
2026-12-02 09:08:43 UTC  CROP  P26 P26_c01.jpg scan_box=291,1736,1023,1860 size=700x119
2026-12-02 09:08:43 UTC  CROP  P27 P27_c01.jpg scan_box=843,1888,1057,1995 size=700x350
2026-12-02 09:08:43 UTC  CROP  P27 P27_c02.jpg scan_box=969,1910,1231,2014 size=700x278
2026-12-02 09:08:43 UTC  CROP  P29 P29_c01.jpg scan_box=850,2007,1243,2129 size=700x217 on=G05
2026-12-02 09:08:43 UTC  CROP  P30 P30_c01.jpg scan_box=822,2086,1514,2144 size=700x59 on=G05
2026-12-02 09:10:21 UTC  READINGS  places=24 letters=47 seen_sha256=6edf33c786e6cc1ff9bd21887c50bccedec7001299162baf94e22358682809d7
2026-12-02 09:12:46 UTC  CROP  P29 P29_c02.jpg scan_box=112,461,221,565 size=700x668 on=G02
2026-12-02 09:12:46 UTC  CROP  X01 X01_c01.jpg scan_box=946,417,1055,511 size=700x604 on=G01
2026-12-02 09:12:46 UTC  CROP  X02 X02_c01.jpg scan_box=894,874,993,957 size=700x587 on=G03
2026-12-02 09:14:59 UTC  APPLY  places=24 changed=13 page_sha256=50001c5c691cd977b1d73b4848f66cf8283f623b07177533a800b93a46fe7a51 answers_sha256=a4b97da02d039ca2a39170dc426ec4c0e581fb2df5025560755932329fb2667b unknown_commands=0
2026-12-02 09:14:59 UTC  DONE  all conditions hold
2026-12-02 09:31:22 UTC  DONE  all conditions hold
2026-12-02 09:34:20 UTC  DONE  all conditions hold
```
