# How the run worked: Q135_03_135_019

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q135_03_135_019

Page: cote 135, scan 19. Written by tools/done.py from out/progress.log, 2026-12-02 12:19:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 1 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SKELETON | 4 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 11 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 10 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:55:05 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=21
2026-12-02 11:57:16 UTC  CROP  P01 P01_c01.jpg scan_box=641,16,1054,260 size=700x414
2026-12-02 11:57:16 UTC  CROP  P01 P01_c02.jpg scan_box=1167,108,1652,398 size=700x419
2026-12-02 11:57:16 UTC  CROP  P01 P01_c03.jpg scan_box=135,134,483,270 size=700x274
2026-12-02 11:57:16 UTC  CROP  P02 P02_c01.jpg scan_box=566,828,659,914 size=700x647
2026-12-02 11:57:16 UTC  CROP  P05 P05_c01.jpg scan_box=1255,818,1351,886 size=700x496
2026-12-02 11:57:16 UTC  CROP  P07 P07_c01.jpg scan_box=244,932,449,990 size=700x198
2026-12-02 11:57:17 UTC  CROP  P09 P09_c01.jpg scan_box=1510,906,1598,958 size=700x414
2026-12-02 11:57:17 UTC  CROP  P11 P11_c01.jpg scan_box=1288,973,1502,1057 size=700x275
2026-12-02 11:57:17 UTC  CROP  P12 P12_c01.jpg scan_box=505,1538,1058,1671 size=700x168
2026-12-02 11:57:17 UTC  CROP  P13 P13_c01.jpg scan_box=397,1893,488,1957 size=700x492
2026-12-02 11:57:17 UTC  CROP  P14 P14_c01.jpg scan_box=485,1859,588,1953 size=700x639
2026-12-02 11:57:18 UTC  CROP  P15 P15_c01.jpg scan_box=570,1873,669,1956 size=700x587
2026-12-02 11:57:18 UTC  CROP  P16 P16_c01.jpg scan_box=1155,1806,1660,1929 size=700x170
2026-12-02 11:57:18 UTC  CROP  P17 P17_c01.jpg scan_box=1097,1955,1377,2077 size=700x305
2026-12-02 11:57:18 UTC  CROP  P17 P17_c02.jpg scan_box=315,2058,821,2142 size=700x116
2026-12-02 11:57:19 UTC  CROP  P17 P17_c03.jpg scan_box=1017,2102,1460,2196 size=700x149
2026-12-02 11:57:19 UTC  CROP  P18 P18_c01.jpg scan_box=368,2264,593,2337 size=700x227
2026-12-02 11:57:19 UTC  CROP  P19 P19_c01.jpg scan_box=596,2258,970,2340 size=700x153
2026-12-02 11:57:19 UTC  CROP  P20 P20_c01.jpg scan_box=974,2276,1101,2339 size=700x347
2026-12-02 11:57:20 UTC  CROP  P21 P21_c01.jpg scan_box=1141,2291,1234,2345 size=700x406
2026-12-02 12:00:02 UTC  READINGS  places=18 letters=36 seen_sha256=00b16f9aecaf066e3d9fa5b80acbde7aa22a62f308b9d09f21a5c1f1949faea3
2026-12-02 12:02:34 UTC  CROP  P17 P17_c04.jpg scan_box=716,2121,982,2207 size=700x226 on=G05
2026-12-02 12:04:00 UTC  CROP  X01 X01_c01.jpg scan_box=1288,973,1502,1057 size=700x275 on=G02
2026-12-02 12:04:00 UTC  CROP  X02 X02_c01.jpg scan_box=472,2213,742,2276 size=700x163 on=G05
2026-12-02 12:05:36 UTC  APPLY  places=18 changed=8 page_sha256=b9e05be53dde2765925171a808299a64233924176fef8e5b92b7cde7a4c48ee2 answers_sha256=686aae3ae0a2230f76eb8f28a7e8f76cbd2c433b8ac94717b0e6735fe1c677e8 unknown_commands=0
2026-12-02 12:05:36 UTC  DONE  all conditions hold
2026-12-02 12:19:43 UTC  DONE  all conditions hold
```
