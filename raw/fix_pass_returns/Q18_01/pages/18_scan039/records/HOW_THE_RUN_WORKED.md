# How the run worked: Q18_01_18_039

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q18_01_18_039

Page: cote 18, scan 39. Written by tools/done.py from out/progress.log, 2026-12-02 09:39:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 4 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 8 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 20 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 9 |
| kept, without a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:10:33 UTC  PLACES  places=21 pictures=4 his=0 placed_by_map=27
2026-12-02 09:11:21 UTC  CROP  P01 P01_c01.jpg scan_box=245,203,338,272 size=700x519
2026-12-02 09:11:22 UTC  CROP  P06 P06_c01.jpg scan_box=1289,420,1660,521 size=700x191
2026-12-02 09:11:22 UTC  CROP  P07 P07_c01.jpg scan_box=879,523,980,584 size=700x423
2026-12-02 09:11:22 UTC  CROP  P10 P10_c01.jpg scan_box=616,722,967,809 size=700x174
2026-12-02 09:11:22 UTC  CROP  P11 P11_c01.jpg scan_box=529,826,827,929 size=700x242
2026-12-02 09:11:22 UTC  CROP  P11 P11_c02.jpg scan_box=822,818,1137,916 size=700x218
2026-12-02 09:11:22 UTC  CROP  P12 P12_c01.jpg scan_box=904,997,1058,1086 size=700x405
2026-12-02 09:11:23 UTC  CROP  P14 P14_c01.jpg scan_box=194,1182,925,1411 size=700x219
2026-12-02 09:11:23 UTC  CROP  P15 P15_c01.jpg scan_box=1143,1166,1429,1253 size=700x213
2026-12-02 09:11:23 UTC  CROP  P17 P17_c01.jpg scan_box=221,1514,525,1574 size=700x138
2026-12-02 09:11:23 UTC  CROP  P20 P20_c01.jpg scan_box=233,1531,885,1665 size=700x144
2026-12-02 09:11:23 UTC  CROP  P20 P20_c02.jpg scan_box=880,1494,1376,1622 size=700x181
2026-12-02 09:11:24 UTC  CROP  P20 P20_c03.jpg scan_box=1357,1500,1669,1620 size=700x269
2026-12-02 09:11:24 UTC  CROP  P20 P20_c04.jpg scan_box=30,854,206,1243 size=317x700 on=page.jpg
2026-12-02 09:11:24 UTC  CROP  P20 P20_c05.jpg scan_box=30,1239,210,1701 size=273x700 on=page.jpg
2026-12-02 09:11:24 UTC  CROP  P21 P21_c01.jpg scan_box=201,1633,537,1710 size=700x160
2026-12-02 09:11:24 UTC  CROP  P23 P23_c01.jpg scan_box=715,1716,984,1793 size=700x200
2026-12-02 09:11:25 UTC  CROP  P24 P24_c01.jpg scan_box=657,1868,1036,1970 size=700x188
2026-12-02 09:11:25 UTC  CROP  P24 P24_c02.jpg scan_box=1051,1848,1384,1934 size=700x181
2026-12-02 09:11:25 UTC  CROP  P27 P27_c01.jpg scan_box=774,2057,928,2132 size=700x341
2026-12-02 09:11:25 UTC  CROP  P28 P28_c01.jpg scan_box=26,854,202,1587 size=168x700 on=page.jpg
2026-12-02 09:12:37 UTC  CROP  P14 P14_c02.jpg scan_box=622,1249,897,1326 size=700x196
2026-12-02 09:12:37 UTC  CROP  X01 X01_c01.jpg scan_box=1054,1612,1316,1689 size=700x206 on=G03
2026-12-02 09:12:38 UTC  CROP  P20 P20_c06.jpg scan_box=38,865,91,1465 size=62x700 on=page.jpg
2026-12-02 09:13:10 UTC  READINGS  places=21 letters=42 seen_sha256=21277f4128e3ac991d2f8d08efcf75ffce92c07a96c546054b100d81ad9cb1ca
2026-12-02 09:13:45 UTC  CROP  P20 P20_c07.jpg scan_box=1137,1536,1397,1589 size=700x143
2026-12-02 09:15:21 UTC  APPLY  places=21 changed=7 page_sha256=a0227e884d94a673ac4e70e9c9a07987508ba6bf1a2c2c8294772b1e23ea18a8 answers_sha256=0e36e48416cb2abadd93877a593aff0924eb6a3739285d92289ce96e819eff50 unknown_commands=0
2026-12-02 09:15:21 UTC  DONE  all conditions hold
2026-12-02 09:39:21 UTC  DONE  all conditions hold
```
