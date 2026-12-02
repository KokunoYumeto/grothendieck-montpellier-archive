# How the run worked: Q161x3_03_161-3_020

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x3_03_161-3_020

Page: cote 161-3, scan 20. Written by tools/done.py from out/progress.log, 2026-12-02 09:49:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 2 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 3 |
| SENSE | 3 |
| SKELETON | 1 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 16 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 9 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:32:05 UTC  PLACES  places=17 pictures=7 his=0 placed_by_map=33
2026-12-02 09:33:39 UTC  CROP  P01 P01_c01.jpg scan_box=303,88,358,158 size=550x700
2026-12-02 09:33:40 UTC  CROP  P02 P02_c01.jpg scan_box=903,93,1019,169 size=700x459
2026-12-02 09:33:40 UTC  CROP  P04 P04_c01.jpg scan_box=645,297,755,365 size=700x433
2026-12-02 09:33:40 UTC  CROP  P05 P05_c01.jpg scan_box=1199,241,1454,358 size=700x321
2026-12-02 09:33:40 UTC  CROP  P06 P06_c01.jpg scan_box=180,372,419,434 size=700x182
2026-12-02 09:33:40 UTC  CROP  P07 P07_c01.jpg scan_box=549,405,873,473 size=700x147
2026-12-02 09:33:40 UTC  CROP  P08 P08_c01.jpg scan_box=1127,388,1521,534 size=700x259
2026-12-02 09:33:40 UTC  CROP  P10 P10_c01.jpg scan_box=674,618,974,744 size=700x294
2026-12-02 09:33:41 UTC  CROP  P11 P11_c01.jpg scan_box=589,765,994,875 size=700x190
2026-12-02 09:33:41 UTC  CROP  P13 P13_c01.jpg scan_box=546,939,851,1034 size=700x218
2026-12-02 09:33:41 UTC  CROP  P18 P18_c01.jpg scan_box=964,1327,1218,1448 size=700x333
2026-12-02 09:33:41 UTC  CROP  P19 P19_c01.jpg scan_box=671,1513,902,1595 size=700x248
2026-12-02 09:33:41 UTC  CROP  P19 P19_c02.jpg scan_box=1192,1483,1701,1580 size=700x133
2026-12-02 09:33:41 UTC  CROP  P23 P23_c01.jpg scan_box=190,1658,259,1728 size=690x700
2026-12-02 09:33:41 UTC  CROP  P27 P27_c01.jpg scan_box=424,1740,529,1898 size=465x700
2026-12-02 09:33:42 UTC  CROP  P27 P27_c02.jpg scan_box=590,1749,791,1844 size=700x331
2026-12-02 09:33:42 UTC  CROP  P28 P28_c01.jpg scan_box=549,1853,771,1918 size=700x205
2026-12-02 09:33:42 UTC  CROP  P33 P33_c01.jpg scan_box=510,1969,928,2056 size=700x146
2026-12-02 09:33:42 UTC  CROP  P33 P33_c02.jpg scan_box=929,1966,1226,2048 size=700x193
2026-12-02 09:33:42 UTC  CROP  P33 P33_c03.jpg scan_box=521,2061,1244,2144 size=700x80
2026-12-02 09:35:22 UTC  READINGS  places=17 letters=34 seen_sha256=d3b048c2ecf1c9527a8684b96f14f4f36184467fae52b4a756749d11567b3d5c
2026-12-02 09:35:52 UTC  CROP  P17 P17_c01.jpg scan_box=901,1192,1160,1271 size=700x214
2026-12-02 09:35:52 UTC  CROP  X01 X01_c01.jpg scan_box=195,1736,264,1785 size=700x497 on=G07
2026-12-02 09:35:52 UTC  CROP  P19 P19_c03.jpg scan_box=1126,1511,1194,1567 size=700x576
2026-12-02 09:35:52 UTC  CROP  P06 P06_c02.jpg scan_box=217,383,263,421 size=700x578
2026-12-02 09:38:34 UTC  APPLY  places=17 changed=8 page_sha256=3504c7792f15a59bfdf0a49389a7a68dc1fba80bf036e44e0bc27a57e5b026b4 answers_sha256=9281c687f22808d078fc15a82fb566f72ab16a7f42d271999af3f9ac8dca2261 unknown_commands=0
2026-12-02 09:38:34 UTC  DONE  all conditions hold
2026-12-02 09:44:51 UTC  DONE  all conditions hold
2026-12-02 09:49:51 UTC  DONE  all conditions hold
```
