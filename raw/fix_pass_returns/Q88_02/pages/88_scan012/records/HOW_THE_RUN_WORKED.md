# How the run worked: Q88_02_88_012

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q88_02_88_012

Page: cote 88, scan 12. Written by tools/done.py from out/progress.log, 2026-12-02 12:18:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 6 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| PLAIN | 2 |
| SENSE | 3 |
| SKELETON | 5 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 16 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 9 |
| kept, without a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:52:52 UTC  PLACES  places=24 pictures=6 his=0 placed_by_map=26
2026-12-02 11:55:10 UTC  CROP  P01 P01_c01.jpg scan_box=957,78,1046,137 size=700x464
2026-12-02 11:55:10 UTC  CROP  P02 P02_c01.jpg scan_box=225,151,415,265 size=700x420
2026-12-02 11:55:10 UTC  CROP  P03 P03_c01.jpg scan_box=633,161,719,248 size=692x700
2026-12-02 11:55:11 UTC  CROP  P05 P05_c01.jpg scan_box=1145,174,1248,256 size=700x557
2026-12-02 11:55:11 UTC  CROP  P08 P08_c01.jpg scan_box=644,642,1260,739 size=700x110
2026-12-02 11:55:11 UTC  CROP  P09 P09_c01.jpg scan_box=1341,593,1645,713 size=700x276
2026-12-02 11:55:11 UTC  CROP  P10 P10_c01.jpg scan_box=994,712,1128,853 size=665x700
2026-12-02 11:55:12 UTC  CROP  P11 P11_c01.jpg scan_box=909,818,1346,917 size=700x159
2026-12-02 11:55:12 UTC  CROP  P12 P12_c01.jpg scan_box=258,1186,334,1248 size=700x571
2026-12-02 11:55:12 UTC  CROP  P19 P19_c01.jpg scan_box=657,1534,944,1636 size=700x249
2026-12-02 11:55:12 UTC  CROP  P19 P19_c02.jpg scan_box=1092,1526,1224,1591 size=700x345
2026-12-02 11:55:12 UTC  CROP  P20 P20_c01.jpg scan_box=788,1655,971,1737 size=700x314
2026-12-02 11:55:13 UTC  CROP  P20 P20_c02.jpg scan_box=985,1655,1293,1733 size=700x177
2026-12-02 11:55:13 UTC  CROP  P21 P21_c01.jpg scan_box=1169,1839,1416,1900 size=700x173
2026-12-02 11:55:13 UTC  CROP  P22 P22_c01.jpg scan_box=1056,2040,1518,2108 size=700x103
2026-12-02 11:55:13 UTC  CROP  P23 P23_c01.jpg scan_box=1070,2122,1238,2177 size=700x229
2026-12-02 11:55:13 UTC  CROP  P24 P24_c01.jpg scan_box=1174,2088,1372,2146 size=700x205
2026-12-02 11:55:14 UTC  CROP  P26 P26_c01.jpg scan_box=1272,2210,1599,2281 size=700x152
2026-12-02 11:55:14 UTC  CROP  P27 P27_c01.jpg scan_box=23,1393,422,1628 size=700x412 on=page.jpg
2026-12-02 11:55:14 UTC  CROP  P28 P28_c01.jpg scan_box=27,1580,419,1788 size=700x371 on=page.jpg
2026-12-02 11:58:05 UTC  READINGS  places=24 letters=46 seen_sha256=429289f68dcce7dce51d9c1c42e2a174f146116c8e7156b7a3f4bd8a064fb1b0
2026-12-02 12:00:03 UTC  CROP  P19 P19_c03.jpg scan_box=1093,1538,1165,1586 size=700x467
2026-12-02 12:00:03 UTC  CROP  P24 P24_c02.jpg scan_box=1264,2075,1357,2131 size=700x422
2026-12-02 12:01:03 UTC  CROP  X01 X01_c01.jpg scan_box=423,2195,732,2309 size=700x258 on=G05
2026-12-02 12:01:03 UTC  CROP  X01 X01_c02.jpg scan_box=753,2190,1105,2299 size=700x217 on=G05
2026-12-02 12:02:27 UTC  APPLY  places=24 changed=10 page_sha256=726a89502a1b261235fe94edc865cc17382b6024827de35b9721c98411e56d53 answers_sha256=8082a9bd804acb98c3b65e9abf0e2f302b78429889eb2ee24d2c40d8d595ad75 unknown_commands=0
2026-12-02 12:02:27 UTC  DONE  all conditions hold
2026-12-02 12:16:32 UTC  APPLY  places=24 changed=10 page_sha256=15646a4bd23b134859fd08676e16cec603bc03b5e85ffca3404956230ee3624b answers_sha256=cbdc47d9b4f81f578124a24c25dec81cb8daf7ec581677e491a3afffbe68e9fe unknown_commands=0
2026-12-02 12:16:32 UTC  DONE  all conditions hold
2026-12-02 12:18:58 UTC  DONE  all conditions hold
```
