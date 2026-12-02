# How the run worked: Q94_03_94_016

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q94_03_94_016

Page: cote 94, scan 16. Written by tools/done.py from out/progress.log, 2026-12-02 12:45:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 4 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 12 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:07:42 UTC  PLACES  places=18 pictures=6 his=0 placed_by_map=23
2026-12-02 12:08:44 UTC  CROP  P01 P01_c01.jpg scan_box=630,329,940,404 size=700x169
2026-12-02 12:08:44 UTC  CROP  P01 P01_c02.jpg scan_box=1222,327,1505,421 size=700x233
2026-12-02 12:08:45 UTC  CROP  P03 P03_c01.jpg scan_box=1183,405,1406,484 size=700x248
2026-12-02 12:08:45 UTC  CROP  P05 P05_c01.jpg scan_box=1245,652,1538,748 size=700x229
2026-12-02 12:08:45 UTC  CROP  P06 P06_c01.jpg scan_box=403,999,884,1073 size=700x108
2026-12-02 12:08:45 UTC  CROP  P07 P07_c01.jpg scan_box=622,1069,835,1143 size=700x243
2026-12-02 12:08:45 UTC  CROP  P08 P08_c01.jpg scan_box=1316,1055,1411,1110 size=700x405
2026-12-02 12:08:45 UTC  CROP  P09 P09_c01.jpg scan_box=256,1228,382,1381 size=576x700
2026-12-02 12:08:46 UTC  CROP  P10 P10_c01.jpg scan_box=820,1267,933,1329 size=700x384
2026-12-02 12:08:46 UTC  CROP  P12 P12_c01.jpg scan_box=750,1433,937,1500 size=700x251
2026-12-02 12:08:46 UTC  CROP  P12 P12_c02.jpg scan_box=1063,1423,1173,1504 size=700x515
2026-12-02 12:08:46 UTC  CROP  P13 P13_c01.jpg scan_box=1447,1472,1666,1600 size=700x409
2026-12-02 12:08:46 UTC  CROP  P14 P14_c01.jpg scan_box=1073,1571,1255,1657 size=700x331
2026-12-02 12:08:47 UTC  CROP  P15 P15_c01.jpg scan_box=811,1771,934,1841 size=700x398
2026-12-02 12:08:47 UTC  CROP  P15 P15_c02.jpg scan_box=954,1768,1103,1840 size=700x338
2026-12-02 12:08:47 UTC  CROP  P16 P16_c01.jpg scan_box=807,1865,987,1937 size=700x280
2026-12-02 12:08:47 UTC  CROP  P17 P17_c01.jpg scan_box=863,1948,932,2038 size=537x700
2026-12-02 12:08:47 UTC  CROP  P18 P18_c01.jpg scan_box=1059,1960,1112,2033 size=508x700
2026-12-02 12:08:48 UTC  CROP  P19 P19_c01.jpg scan_box=557,2033,614,2090 size=700x700
2026-12-02 12:08:48 UTC  CROP  P21 P21_c01.jpg scan_box=1156,2005,1439,2079 size=700x183
2026-12-02 12:08:48 UTC  CROP  P22 P22_c01.jpg scan_box=420,2084,610,2135 size=700x188
2026-12-02 12:10:04 UTC  READINGS  places=18 letters=34 seen_sha256=2b1dfe85ecc4951af2c928b1ec83e7c2887d504f820f51c206168759adcb7a57
2026-12-02 12:11:19 UTC  CROP  P08 P08_c02.jpg scan_box=1261,72,1440,167 size=700x372 on=page.jpg
2026-12-02 12:11:19 UTC  CROP  P13 P13_c02.jpg scan_box=1588,1499,1659,1575 size=654x700
2026-12-02 12:11:19 UTC  CROP  P21 P21_c02.jpg scan_box=1054,2032,1161,2079 size=700x307
2026-12-02 12:13:08 UTC  APPLY  places=18 changed=5 page_sha256=0f597209775bd2dc66ed58d753ad51beae52e16ec41714a8b710bfa2c1284ea6 answers_sha256=e53cae8de4c9fae45bd45e5d6a38c201ee2a8a6bd1d725ef5c632458722a9249 unknown_commands=0
2026-12-02 12:13:08 UTC  DONE  all conditions hold
2026-12-02 12:40:31 UTC  APPLY  places=18 changed=6 page_sha256=5499ada73dabac1434e77e6e191a7e5d3bf3e04e2280962eaddd91dabcf1de7b answers_sha256=834561edde255a756fcb394fc1f3d1752f286264d7bbf74338fe5353a5c334e1 unknown_commands=0
2026-12-02 12:40:32 UTC  DONE  all conditions hold
2026-12-02 12:45:59 UTC  DONE  all conditions hold
```
