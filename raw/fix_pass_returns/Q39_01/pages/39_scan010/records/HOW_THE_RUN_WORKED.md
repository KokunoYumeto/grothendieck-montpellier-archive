# How the run worked: Q39_01_39_010

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q39_01_39_010

Page: cote 39, scan 10. Written by tools/done.py from out/progress.log, 2026-12-02 09:52:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 4 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:28:23 UTC  PLACES  places=14 pictures=7 his=0 placed_by_map=29
2026-12-02 09:29:42 UTC  CROP  P05 P05_c01.jpg scan_box=940,440,1070,534 size=700x506
2026-12-02 09:29:42 UTC  CROP  P11 P11_c01.jpg scan_box=237,862,625,952 size=700x162
2026-12-02 09:29:43 UTC  CROP  P12 P12_c01.jpg scan_box=827,861,1002,947 size=700x344
2026-12-02 09:29:43 UTC  CROP  P13 P13_c01.jpg scan_box=917,932,1335,1009 size=700x129
2026-12-02 09:29:43 UTC  CROP  P19 P19_c01.jpg scan_box=523,1260,747,1352 size=700x288
2026-12-02 09:29:43 UTC  CROP  P21 P21_c01.jpg scan_box=1438,1354,1627,1448 size=700x348
2026-12-02 09:29:43 UTC  CROP  P27 P27_c01.jpg scan_box=308,1698,828,1793 size=700x128
2026-12-02 09:29:43 UTC  CROP  P29 P29_c01.jpg scan_box=398,1764,738,1882 size=700x243
2026-12-02 09:29:44 UTC  CROP  P29 P29_c02.jpg scan_box=851,1974,1550,2090 size=700x116
2026-12-02 09:29:44 UTC  CROP  P29 P29_c03.jpg scan_box=330,2159,828,2332 size=700x243
2026-12-02 09:29:44 UTC  CROP  P32 P32_c01.jpg scan_box=30,846,250,1067 size=697x700 on=G03
2026-12-02 09:29:44 UTC  CROP  P35 P35_c01.jpg scan_box=10,1760,278,2071 size=603x700
2026-12-02 09:29:44 UTC  CROP  P36 P36_c01.jpg scan_box=31,2088,238,2283 size=700x659 on=G05
2026-12-02 09:29:44 UTC  CROP  X01 X01_c01.jpg scan_box=323,198,468,272 size=700x357 on=G01
2026-12-02 09:29:45 UTC  CROP  X02 X02_c01.jpg scan_box=971,763,1390,855 size=700x154 on=G02
2026-12-02 09:31:13 UTC  READINGS  places=14 letters=27 seen_sha256=1870c882ac028c84c87df662ff8803eb1c99f54cbb6525a8190752f7f59bd237
2026-12-02 09:33:27 UTC  CROP  P13 P13_c02.jpg scan_box=261,924,585,994 size=700x151 on=G02
2026-12-02 09:33:27 UTC  CROP  P27 P27_c02.jpg scan_box=485,1693,859,1792 size=700x185 on=G05
2026-12-02 09:35:10 UTC  APPLY  places=14 changed=9 page_sha256=72e7e043ad94e4c55f179efde263533f2f103aa355190e57fc1a9e513cb2e587 answers_sha256=4006f53247b837826b72d0213f23e27de0cd709dc2fe3e7e2c594d5efb367791 unknown_commands=0
2026-12-02 09:35:10 UTC  DONE  all conditions hold
2026-12-02 09:52:25 UTC  DONE  all conditions hold
```
