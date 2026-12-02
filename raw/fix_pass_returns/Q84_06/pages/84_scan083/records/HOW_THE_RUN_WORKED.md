# How the run worked: Q84_06_84_083

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q84_06_84_083

Page: cote 84, scan 83. Written by tools/done.py from out/progress.log, 2026-12-02 09:40:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 3 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 2 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 8 |
| SENSE | 3 |
| SKELETON | 5 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 15 |
| low | 2 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 13 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:09:15 UTC  PLACES  places=25 pictures=6 his=0 placed_by_map=37
2026-12-02 09:10:38 UTC  CROP  P02 P02_c01.jpg scan_box=415,212,958,288 size=700x98
2026-12-02 09:10:38 UTC  CROP  P04 P04_c01.jpg scan_box=1460,272,1665,364 size=700x314
2026-12-02 09:10:39 UTC  CROP  P08 P08_c01.jpg scan_box=1010,464,1265,552 size=700x242
2026-12-02 09:10:39 UTC  CROP  P08 P08_c02.jpg scan_box=1262,465,1618,560 size=700x187
2026-12-02 09:10:39 UTC  CROP  P09 P09_c01.jpg scan_box=238,570,560,664 size=700x204
2026-12-02 09:10:39 UTC  CROP  P10 P10_c01.jpg scan_box=535,684,960,788 size=700x171
2026-12-02 09:10:39 UTC  CROP  P10 P10_c02.jpg scan_box=1197,650,1664,806 size=700x234 on=page
2026-12-02 09:10:39 UTC  CROP  P11 P11_c01.jpg scan_box=196,880,276,941 size=700x534
2026-12-02 09:10:40 UTC  CROP  P12 P12_c01.jpg scan_box=517,1016,1069,1139 size=700x156
2026-12-02 09:10:40 UTC  CROP  P12 P12_c02.jpg scan_box=1105,990,1471,1080 size=700x172
2026-12-02 09:10:40 UTC  CROP  P13 P13_c01.jpg scan_box=938,1125,1292,1193 size=700x134
2026-12-02 09:10:40 UTC  CROP  P16 P16_c01.jpg scan_box=846,1302,1158,1418 size=700x260
2026-12-02 09:10:40 UTC  CROP  P18 P18_c01.jpg scan_box=453,1537,699,1652 size=700x327
2026-12-02 09:10:40 UTC  CROP  P19 P19_c01.jpg scan_box=1157,1526,1638,1624 size=700x143
2026-12-02 09:10:41 UTC  CROP  P20 P20_c01.jpg scan_box=1305,1609,1401,1681 size=700x525
2026-12-02 09:10:41 UTC  CROP  P21 P21_c01.jpg scan_box=1410,1603,1502,1682 size=700x601
2026-12-02 09:10:41 UTC  CROP  P26 P26_c01.jpg scan_box=491,1925,991,2047 size=700x171
2026-12-02 09:10:41 UTC  CROP  P26 P26_c02.jpg scan_box=1039,1934,1323,2034 size=700x246
2026-12-02 09:10:41 UTC  CROP  P27 P27_c01.jpg scan_box=527,2069,688,2138 size=700x300
2026-12-02 09:10:41 UTC  CROP  P28 P28_c01.jpg scan_box=306,2151,402,2247 size=700x700
2026-12-02 09:10:41 UTC  CROP  P29 P29_c01.jpg scan_box=402,2121,656,2232 size=700x306
2026-12-02 09:10:42 UTC  CROP  P30 P30_c01.jpg scan_box=533,2162,690,2235 size=700x325
2026-12-02 09:10:42 UTC  CROP  P31 P31_c01.jpg scan_box=846,2145,1190,2226 size=700x165
2026-12-02 09:10:42 UTC  CROP  P32 P32_c01.jpg scan_box=1252,2125,1652,2226 size=700x177
2026-12-02 09:10:42 UTC  CROP  P33 P33_c01.jpg scan_box=389,2224,514,2297 size=700x409
2026-12-02 09:10:42 UTC  CROP  P35 P35_c01.jpg scan_box=1268,2201,1442,2278 size=700x310
2026-12-02 09:10:42 UTC  CROP  P38 P38_c01.jpg scan_box=22,2127,277,2344 size=700x596 on=G06
2026-12-02 09:10:42 UTC  CROP  P38 P38_c02.jpg scan_box=203,2012,503,2190 size=700x415 on=G06
2026-12-02 09:11:54 UTC  CROP  P10 P10_c03.jpg scan_box=1576,658,1676,746 size=700x616 on=page
2026-12-02 09:13:11 UTC  READINGS  places=25 letters=50 seen_sha256=dc1fea8f89a7724fb045d5bbb194d3690d9e6312e3bd65ae702538a142eca52f
2026-12-02 09:15:36 UTC  CROP-REFUSED  P02 used=29 cap=29
2026-12-02 09:15:36 UTC  CROP-REFUSED  P27 used=29 cap=29
2026-12-02 09:15:37 UTC  CROP-REFUSED  P26 used=29 cap=29
2026-12-02 09:17:39 UTC  APPLY  places=25 changed=10 page_sha256=31b6f9fcb21f6416610b5a229447167e7eb23f5baebd75bc69ec46094a9900a4 answers_sha256=4982bfbce71688a39574fff9bd1746e619984c1abd65bf94297309abf4816fb1 unknown_commands=0
2026-12-02 09:17:39 UTC  DONE  all conditions hold
2026-12-02 09:40:00 UTC  DONE  all conditions hold
```
