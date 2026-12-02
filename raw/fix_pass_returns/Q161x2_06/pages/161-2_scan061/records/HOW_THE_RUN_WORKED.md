# How the run worked: Q161x2_06_161-2_061

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x2_06_161-2_061

Page: cote 161-2, scan 61. Written by tools/done.py from out/progress.log, 2026-12-02 08:59:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 9 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 13 |
| low | 9 |
| medium | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 15 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:37:36 UTC  PLACES  places=23 pictures=8 his=0 placed_by_map=38
2026-12-02 08:38:58 UTC  CROP  P01 P01_c01.jpg scan_box=519,114,786,184 size=700x184
2026-12-02 08:38:58 UTC  CROP  P02 P02_c01.jpg scan_box=385,185,678,296 size=700x265
2026-12-02 08:38:58 UTC  CROP  P03 P03_c01.jpg scan_box=746,312,909,357 size=700x193
2026-12-02 08:38:59 UTC  CROP  P05 P05_c01.jpg scan_box=1237,305,1661,377 size=700x119
2026-12-02 08:38:59 UTC  CROP  P07 P07_c01.jpg scan_box=515,385,865,466 size=700x162
2026-12-02 08:38:59 UTC  CROP  P11 P11_c01.jpg scan_box=1264,458,1417,532 size=700x339
2026-12-02 08:38:59 UTC  CROP  P17 P17_c01.jpg scan_box=498,706,608,774 size=700x433
2026-12-02 08:38:59 UTC  CROP  P20 P20_c01.jpg scan_box=1323,720,1532,776 size=700x188
2026-12-02 08:39:00 UTC  CROP  P21 P21_c01.jpg scan_box=560,848,1095,909 size=700x80
2026-12-02 08:39:00 UTC  CROP  P23 P23_c01.jpg scan_box=825,835,1676,946 size=700x91
2026-12-02 08:39:00 UTC  CROP  P23 P23_c02.jpg scan_box=133,902,814,1013 size=700x114
2026-12-02 08:39:00 UTC  CROP  P26 P26_c01.jpg scan_box=308,1125,385,1200 size=700x682
2026-12-02 08:39:00 UTC  CROP  P27 P27_c01.jpg scan_box=653,1120,903,1189 size=700x193
2026-12-02 08:39:01 UTC  CROP  P30 P30_c01.jpg scan_box=243,1208,873,1314 size=700x118
2026-12-02 08:39:01 UTC  CROP  P30 P30_c02.jpg scan_box=1020,1295,1611,1447 size=700x180
2026-12-02 08:39:01 UTC  CROP  P31 P31_c01.jpg scan_box=444,1407,907,1538 size=700x198 on=G06
2026-12-02 08:39:01 UTC  CROP  P31 P31_c02.jpg scan_box=828,1412,1280,1564 size=700x235 on=G06
2026-12-02 08:39:01 UTC  CROP  P32 P32_c01.jpg scan_box=1149,1571,1440,1644 size=700x176
2026-12-02 08:39:02 UTC  CROP  P32 P32_c02.jpg scan_box=606,1642,882,1711 size=700x175
2026-12-02 08:39:02 UTC  CROP  P33 P33_c01.jpg scan_box=234,1761,751,1870 size=700x148
2026-12-02 08:39:02 UTC  CROP  P34 P34_c01.jpg scan_box=1307,1813,1682,1938 size=700x233
2026-12-02 08:39:02 UTC  CROP  P35 P35_c01.jpg scan_box=224,1931,491,1989 size=700x152
2026-12-02 08:39:03 UTC  CROP  P36 P36_c01.jpg scan_box=501,1934,601,1984 size=700x350
2026-12-02 08:39:03 UTC  CROP  P38 P38_c01.jpg scan_box=1084,1917,1647,1981 size=700x80
2026-12-02 08:39:03 UTC  CROP  P39 P39_c01.jpg scan_box=1053,14,1721,193 size=700x188 on=G01
2026-12-02 08:39:03 UTC  CROP  P39 P39_c02.jpg scan_box=1099,157,1721,299 size=700x160 on=G01
2026-12-02 08:39:03 UTC  CROP  P40 P40_c01.jpg scan_box=19,2114,154,2225 size=700x576
2026-12-02 08:40:43 UTC  READINGS  places=23 letters=46 seen_sha256=fb34b88289f2660962c0ce2f3a0ff6208cb380163b6bcfaefd13fdc1bc758e67
2026-12-02 08:41:13 UTC  CROP  P40 P40_c02.jpg scan_box=1307,1808,1685,1949 size=700x261 on=G08
2026-12-02 08:41:13 UTC  CROP  P01 P01_c02.jpg scan_box=676,107,776,168 size=700x427
2026-12-02 08:41:13 UTC  CROP  X01 X01_c01.jpg scan_box=236,2079,1658,2198 size=700x59 on=page.jpg
2026-12-02 08:45:13 UTC  APPLY  places=23 changed=7 page_sha256=dc0a5deb965e372433f660a8a50f546a24e3022c0b6973e304968bf73912b057 answers_sha256=ff567f25c3fbb4d8238db65eea031c24742576312cdc83a19538d01247253efe unknown_commands=0
2026-12-02 08:45:13 UTC  DONE  all conditions hold
2026-12-02 08:56:34 UTC  DONE  all conditions hold
2026-12-02 08:59:51 UTC  DONE  all conditions hold
```
