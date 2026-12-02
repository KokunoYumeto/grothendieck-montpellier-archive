# How the run worked: Q85_14_85_073

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q85_14_85_073

Page: cote 85, scan 73. Written by tools/done.py from out/progress.log, 2026-12-02 09:16:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 4 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:33:43 UTC  PLACES  places=14 pictures=6 his=0 placed_by_map=15
2026-12-02 08:35:17 UTC  CROP  P01 P01_c01.jpg scan_box=206,525,623,620 size=700x159
2026-12-02 08:35:17 UTC  CROP  P02 P02_c01.jpg scan_box=923,323,1136,462 size=700x457
2026-12-02 08:35:17 UTC  CROP  P02 P02_c02.jpg scan_box=1174,374,1590,572 size=700x333
2026-12-02 08:35:17 UTC  CROP  P03 P03_c01.jpg scan_box=1092,541,1267,619 size=700x312
2026-12-02 08:35:18 UTC  CROP  P04 P04_c01.jpg scan_box=629,617,1115,728 size=700x160
2026-12-02 08:35:18 UTC  CROP  P06 P06_c01.jpg scan_box=1060,1118,1637,1302 size=700x223
2026-12-02 08:35:18 UTC  CROP  P07 P07_c01.jpg scan_box=160,1229,521,1354 size=700x242
2026-12-02 08:35:18 UTC  CROP  P08 P08_c01.jpg scan_box=215,1803,655,1890 size=700x138
2026-12-02 08:35:18 UTC  CROP  P10 P10_c01.jpg scan_box=1023,1939,1126,1980 size=700x279
2026-12-02 08:35:18 UTC  CROP  P11 P11_c01.jpg scan_box=1344,1876,1662,1960 size=700x185
2026-12-02 08:35:19 UTC  CROP  P12 P12_c01.jpg scan_box=851,1983,968,2042 size=700x353
2026-12-02 08:35:19 UTC  CROP  P13 P13_c01.jpg scan_box=1397,2030,1655,2098 size=700x184
2026-12-02 08:35:19 UTC  CROP  P14 P14_c01.jpg scan_box=1411,2028,1654,2236 size=700x599
2026-12-02 08:35:19 UTC  CROP  P15 P15_c01.jpg scan_box=646,2155,1044,2269 size=700x201
2026-12-02 08:35:19 UTC  CROP  P15 P15_c02.jpg scan_box=914,2255,1346,2344 size=700x144
2026-12-02 08:35:20 UTC  CROP  P16 P16_c01.jpg scan_box=3,1942,415,2325 size=700x651
2026-12-02 08:36:59 UTC  READINGS  places=14 letters=28 seen_sha256=81ef0d4cb1f56eec6789d46ba099c2afa76aff43ba237282883c5d3235aa1c66
2026-12-02 08:37:57 UTC  CROP  P02 P02_c03.jpg scan_box=764,195,925,316 size=700x526
2026-12-02 08:37:57 UTC  CROP  P04 P04_c02.jpg scan_box=278,687,520,795 size=700x312
2026-12-02 08:37:57 UTC  CROP  P15 P15_c03.jpg scan_box=299,2161,579,2258 size=700x242
2026-12-02 08:40:15 UTC  APPLY  places=14 changed=9 page_sha256=bdc5576e72e556c392ef3c1d459802fe0875b022f8ac7e348205b88f82307874 answers_sha256=09974da7c1d08307cb796a67165ec9f96418695b20900dfb04becd870725bf9a unknown_commands=0
2026-12-02 08:40:16 UTC  DONE  all conditions hold
2026-12-02 08:42:22 UTC  DONE  all conditions hold
2026-12-02 09:14:24 UTC  APPLY  places=14 changed=10 page_sha256=6cd838a6cb07429ec235b9932b5713ec6a3f4789cbc4084c043a49c0d55e7f65 answers_sha256=e215890d9ae64e52879d8465116b6ab75dc7cf6d470679680fd47a896f22625c unknown_commands=0
2026-12-02 09:14:24 UTC  DONE  all conditions hold
2026-12-02 09:16:15 UTC  DONE  all conditions hold
```
