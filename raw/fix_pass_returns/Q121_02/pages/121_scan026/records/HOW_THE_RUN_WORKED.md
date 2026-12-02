# How the run worked: Q121_02_121_026

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q121_02_121_026

Page: cote 121, scan 26. Written by tools/done.py from out/progress.log, 2026-12-02 09:52:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 1 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 7 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 11 |
| low | 4 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 17 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:23:05 UTC  PLACES  places=22 pictures=4 his=0 placed_by_map=28
2026-12-02 09:24:37 UTC  CROP  P01 P01_c01.jpg scan_box=836,109,912,173 size=700x589
2026-12-02 09:24:38 UTC  CROP  P02 P02_c01.jpg scan_box=1004,159,1210,235 size=700x258
2026-12-02 09:24:38 UTC  CROP  P03 P03_c01.jpg scan_box=193,224,304,287 size=700x397
2026-12-02 09:24:38 UTC  CROP  P05 P05_c01.jpg scan_box=622,350,934,567 size=700x487
2026-12-02 09:24:38 UTC  CROP  P05 P05_c02.jpg scan_box=793,340,924,431 size=700x486
2026-12-02 09:24:38 UTC  CROP  P06 P06_c01.jpg scan_box=1253,550,1581,614 size=700x137 on=G02
2026-12-02 09:24:38 UTC  CROP  P07 P07_c01.jpg scan_box=1319,463,1650,592 size=700x273
2026-12-02 09:24:39 UTC  CROP  P08 P08_c01.jpg scan_box=1072,600,1243,692 size=700x377
2026-12-02 09:24:39 UTC  CROP  P09 P09_c01.jpg scan_box=1040,672,1182,754 size=700x404
2026-12-02 09:24:39 UTC  CROP  P10 P10_c01.jpg scan_box=1433,676,1514,762 size=659x700
2026-12-02 09:24:39 UTC  CROP  P12 P12_c01.jpg scan_box=1264,800,1627,902 size=700x197
2026-12-02 09:24:40 UTC  CROP  P12 P12_c02.jpg scan_box=186,934,542,1016 size=700x161
2026-12-02 09:24:40 UTC  CROP  P13 P13_c01.jpg scan_box=448,1006,714,1113 size=700x282
2026-12-02 09:24:41 UTC  CROP  P15 P15_c01.jpg scan_box=697,1169,1157,1257 size=700x134
2026-12-02 09:24:41 UTC  CROP  P16 P16_c01.jpg scan_box=1443,1199,1607,1297 size=700x418
2026-12-02 09:24:41 UTC  CROP  P17 P17_c01.jpg scan_box=1120,1336,1499,1422 size=700x159
2026-12-02 09:24:41 UTC  CROP  P18 P18_c01.jpg scan_box=1155,1453,1619,1535 size=700x124
2026-12-02 09:24:41 UTC  CROP  P19 P19_c01.jpg scan_box=253,1634,491,1713 size=700x232
2026-12-02 09:24:41 UTC  CROP  P21 P21_c01.jpg scan_box=1051,1592,1165,1684 size=700x565
2026-12-02 09:24:42 UTC  CROP  P24 P24_c01.jpg scan_box=204,1802,452,1891 size=700x251
2026-12-02 09:24:42 UTC  CROP  P25 P25_c01.jpg scan_box=1212,1745,1362,1869 size=700x579
2026-12-02 09:24:42 UTC  CROP  P26 P26_c01.jpg scan_box=1421,1811,1584,1893 size=700x352
2026-12-02 09:24:42 UTC  CROP  P27 P27_c01.jpg scan_box=513,2020,714,2111 size=700x317
2026-12-02 09:24:42 UTC  CROP  P28 P28_c01.jpg scan_box=1139,2005,1512,2115 size=700x206
2026-12-02 09:27:13 UTC  READINGS  places=22 letters=43 seen_sha256=f651d5b33786867cef6ddc7d63d0bcc4ec6e2a08ae3c971e2f43c8bfa9fd8a5e
2026-12-02 09:29:48 UTC  APPLY  places=22 changed=5 page_sha256=4edeaa756977dca19683a0230160bfc6d46cbfa892dd263388d702c6e9d5be49 answers_sha256=2f27bb04386c728b24b9c9d245ff7df925100de81b081f2e80bfac95699e0daf unknown_commands=0
2026-12-02 09:29:48 UTC  DONE  all conditions hold
2026-12-02 09:52:21 UTC  DONE  all conditions hold
```
