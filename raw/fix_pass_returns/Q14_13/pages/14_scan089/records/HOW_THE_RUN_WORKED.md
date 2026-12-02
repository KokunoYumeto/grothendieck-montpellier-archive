# How the run worked: Q14_13_14_089

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q14_13_14_089

Page: cote 14, scan 89. Written by tools/done.py from out/progress.log, 2026-12-02 13:11:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 8 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:32:54 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=13
2026-12-02 12:33:47 UTC  CROP  P01 P01_c01.jpg scan_box=1196,354,1290,418 size=700x477
2026-12-02 12:33:48 UTC  CROP  P02 P02_c01.jpg scan_box=170,466,507,561 size=700x197
2026-12-02 12:33:48 UTC  CROP  P03 P03_c01.jpg scan_box=1316,469,1543,533 size=700x197
2026-12-02 12:33:49 UTC  CROP  P04 P04_c01.jpg scan_box=656,613,790,678 size=700x340
2026-12-02 12:33:49 UTC  CROP  P05 P05_c01.jpg scan_box=951,749,1139,836 size=700x324
2026-12-02 12:33:50 UTC  CROP  P06 P06_c01.jpg scan_box=1170,710,1425,816 size=700x291
2026-12-02 12:33:50 UTC  CROP  P08 P08_c01.jpg scan_box=244,987,457,1069 size=700x269
2026-12-02 12:33:50 UTC  CROP  P09 P09_c01.jpg scan_box=350,1394,534,1495 size=700x384
2026-12-02 12:33:51 UTC  CROP  P09 P09_c02.jpg scan_box=1250,1373,1476,1468 size=700x294
2026-12-02 12:33:51 UTC  CROP  P10 P10_c01.jpg scan_box=539,1546,707,1628 size=700x342
2026-12-02 12:33:52 UTC  CROP  P11 P11_c01.jpg scan_box=1442,1627,1668,1877 size=633x700
2026-12-02 12:33:52 UTC  CROP  P11 P11_c02.jpg scan_box=511,1618,784,1742 size=700x318
2026-12-02 12:33:53 UTC  CROP  P12 P12_c01.jpg scan_box=747,1905,1048,1983 size=700x181 on=G04
2026-12-02 12:33:53 UTC  CROP  P13 P13_c01.jpg scan_box=570,1982,938,2045 size=700x120
2026-12-02 12:34:32 UTC  CROP  P12 P12_c02.jpg scan_box=1097,1914,1269,1979 size=700x265 on=G04
2026-12-02 12:35:21 UTC  READINGS  places=12 letters=22 seen_sha256=2d67a3c3fcbf2d6da67b11d4558663d0fc82ba509c31a74a3014b2826a3bb3f2
2026-12-02 12:37:57 UTC  APPLY  places=12 changed=7 page_sha256=f72ccdb3ba66ef81b5a3c7268c9f789f65c05d056d6fa8aa87dff76fda85779f answers_sha256=9c3c68b394063e45f1d4478bde2b2f0062bfc7527a0d03b25fdb5a5fd411a476 unknown_commands=0
2026-12-02 12:37:58 UTC  DONE  all conditions hold
2026-12-02 13:11:49 UTC  DONE  all conditions hold
```
