# How the run worked: Q121_02_121_011

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q121_02_121_011

Page: cote 121, scan 11. Written by tools/done.py from out/progress.log, 2026-12-02 09:52:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 2 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 5 |
| SKELETON | 4 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 10 |
| low | 5 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:08:02 UTC  PLACES  places=21 pictures=5 his=0 placed_by_map=27
2026-12-02 09:09:53 UTC  CROP  P01 P01_c01.jpg scan_box=112,15,248,117 size=700x525
2026-12-02 09:09:54 UTC  CROP  P05 P05_c01.jpg scan_box=539,227,738,318 size=700x320
2026-12-02 09:09:54 UTC  CROP  P07 P07_c01.jpg scan_box=1268,211,1404,313 size=700x525
2026-12-02 09:09:54 UTC  CROP  P11 P11_c01.jpg scan_box=199,678,279,753 size=700x656
2026-12-02 09:09:54 UTC  CROP  P12 P12_c01.jpg scan_box=608,1003,702,1095 size=700x685
2026-12-02 09:09:54 UTC  CROP  P13 P13_c01.jpg scan_box=959,1023,1059,1104 size=700x567
2026-12-02 09:09:54 UTC  CROP  P15 P15_c01.jpg scan_box=824,1106,1019,1180 size=700x266 on=G03
2026-12-02 09:09:55 UTC  CROP  P16 P16_c01.jpg scan_box=1322,1116,1616,1192 size=700x181
2026-12-02 09:09:55 UTC  CROP  P17 P17_c01.jpg scan_box=1165,1690,1443,1806 size=700x292
2026-12-02 09:09:55 UTC  CROP  P18 P18_c01.jpg scan_box=283,1912,390,1999 size=700x569
2026-12-02 09:09:55 UTC  CROP  P19 P19_c01.jpg scan_box=1011,1880,1246,1987 size=700x319
2026-12-02 09:09:55 UTC  CROP  P20 P20_c01.jpg scan_box=378,1978,504,2056 size=700x433 on=G05
2026-12-02 09:09:55 UTC  CROP  P21 P21_c01.jpg scan_box=569,1969,775,2039 size=700x238
2026-12-02 09:09:55 UTC  CROP  P22 P22_c01.jpg scan_box=1075,2142,1324,2231 size=700x250
2026-12-02 09:09:56 UTC  CROP  P23 P23_c01.jpg scan_box=1372,2164,1662,2244 size=700x193
2026-12-02 09:09:56 UTC  CROP  P24 P24_c01.jpg scan_box=853,2184,974,2249 size=700x376
2026-12-02 09:09:56 UTC  CROP  P25 P25_c01.jpg scan_box=1061,2181,1161,2249 size=700x476
2026-12-02 09:09:56 UTC  CROP  P27 P27_c01.jpg scan_box=821,2236,980,2330 size=700x414
2026-12-02 09:09:56 UTC  CROP  P28 P28_c01.jpg scan_box=8,135,260,631 size=356x700
2026-12-02 09:09:56 UTC  CROP  P29 P29_c01.jpg scan_box=0,603,348,1247 size=378x700
2026-12-02 09:09:57 UTC  CROP  P30 P30_c01.jpg scan_box=4,1746,252,2330 size=297x700
2026-12-02 09:10:27 UTC  CROP  P30 P30_c02.jpg scan_box=40,1250,284,1794 size=314x700
2026-12-02 09:10:27 UTC  CROP  P22 P22_c02.jpg scan_box=340,2033,864,2173 size=700x187
2026-12-02 09:11:30 UTC  CROP  P23 P23_c02.jpg scan_box=1287,2140,1652,2197 size=700x109
2026-12-02 09:12:50 UTC  READINGS  places=21 letters=42 seen_sha256=ad02df196433dfa05615d0b17e78ce91910c58c4ccc0359e7a17e056b60bda5c
2026-12-02 09:17:46 UTC  APPLY  places=21 changed=10 page_sha256=c5c4a025ddd275f0b57d04f1d35a082541005fac388be07d5f3a6511eaa0a52d answers_sha256=6235ccfd69e60e1ce7b22802d48bfdd2863f5cb5fb9326bafb7d838ebea2a18a unknown_commands=0
2026-12-02 09:17:46 UTC  DONE  all conditions hold
2026-12-02 09:51:25 UTC  APPLY  places=21 changed=10 page_sha256=c5c4a025ddd275f0b57d04f1d35a082541005fac388be07d5f3a6511eaa0a52d answers_sha256=67ed1a5421972476bcb822407c8ea56c03056bd4cdcb3a2d855eaf274b796cf5 unknown_commands=0
2026-12-02 09:51:25 UTC  DONE  all conditions hold
2026-12-02 09:52:21 UTC  DONE  all conditions hold
```
