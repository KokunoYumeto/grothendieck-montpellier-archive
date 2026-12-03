# How the run worked: Q29_11_29_063

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_11_29_063

Page: cote 29, scan 63. Written by tools/done.py from out/progress.log, 2026-12-03 14:52:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 6 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 2 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 1 |
| SKELETON | 9 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 18 |
| low | 6 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 20 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:47:08 UTC  PLACES  places=25 pictures=4 his=6 placed_by_map=36
2026-12-03 14:48:10 UTC  CROP  P01 P01_c01.jpg scan_box=365,110,677,187 size=700x173
2026-12-03 14:48:10 UTC  CROP  P02 P02_c01.jpg scan_box=1384,116,1621,181 size=700x192
2026-12-03 14:48:10 UTC  CROP  P03 P03_c01.jpg scan_box=627,487,723,556 size=700x503
2026-12-03 14:48:11 UTC  CROP  P04 P04_c01.jpg scan_box=367,599,724,659 size=700x118
2026-12-03 14:48:11 UTC  CROP  P05 P05_c01.jpg scan_box=760,583,1116,662 size=700x155
2026-12-03 14:48:11 UTC  CROP  P06 P06_c01.jpg scan_box=1026,538,1196,628 size=700x371
2026-12-03 14:48:11 UTC  CROP  P07 P07_c01.jpg scan_box=461,625,586,717 size=700x515
2026-12-03 14:48:11 UTC  CROP  P09 P09_c01.jpg scan_box=376,747,619,818 size=700x205
2026-12-03 14:48:11 UTC  CROP  P11 P11_c01.jpg scan_box=1119,746,1586,823 size=700x115
2026-12-03 14:48:12 UTC  CROP  P14 P14_c01.jpg scan_box=1496,813,1697,892 size=700x275
2026-12-03 14:48:12 UTC  CROP  P15 P15_c01.jpg scan_box=756,895,959,961 size=700x228
2026-12-03 14:48:12 UTC  CROP  P16 P16_c01.jpg scan_box=1230,892,1465,964 size=700x214
2026-12-03 14:48:12 UTC  CROP  P20 P20_c01.jpg scan_box=1180,1226,1326,1301 size=700x360
2026-12-03 14:48:12 UTC  CROP  P21 P21_c01.jpg scan_box=345,1342,447,1442 size=700x686
2026-12-03 14:48:13 UTC  CROP  P24 P24_c01.jpg scan_box=1323,1352,1717,1435 size=700x147
2026-12-03 14:48:13 UTC  CROP  P27 P27_c01.jpg scan_box=473,1549,682,1639 size=700x301
2026-12-03 14:48:13 UTC  CROP  P27 P27_c02.jpg scan_box=348,1543,464,1633 size=700x543
2026-12-03 14:48:13 UTC  CROP  P28 P28_c01.jpg scan_box=860,1549,1040,1630 size=700x315
2026-12-03 14:48:13 UTC  CROP  P31 P31_c01.jpg scan_box=685,1753,1049,1836 size=700x160
2026-12-03 14:48:13 UTC  CROP  P33 P33_c01.jpg scan_box=424,1980,563,2048 size=700x342
2026-12-03 14:48:13 UTC  CROP  P34 P34_c01.jpg scan_box=653,1971,780,2037 size=700x364
2026-12-03 14:48:14 UTC  CROP  P35 P35_c01.jpg scan_box=785,1927,956,1992 size=700x266
2026-12-03 14:48:14 UTC  CROP  P36 P36_c01.jpg scan_box=673,2053,754,2126 size=700x631
2026-12-03 14:48:14 UTC  CROP  P36 P36_c02.jpg scan_box=967,2043,1234,2115 size=700x189
2026-12-03 14:49:18 UTC  READINGS  places=25 letters=49 seen_sha256=e1979cace7d5adc946c9967d8e8d2ee2b4cdb1981df2b3436522d459f0bd8b51
2026-12-03 14:51:09 UTC  CROP  X01 X01_c01.jpg scan_box=337,267,1033,440 size=700x174 on=page.jpg
2026-12-03 14:51:09 UTC  CROP  X01 X01_c02.jpg scan_box=1002,267,1646,428 size=700x175 on=page.jpg
2026-12-03 14:52:13 UTC  APPLY  places=25 changed=2 page_sha256=13337d7836208f729dc02d1eb5cb08354af4244118331ef58759e396a8b8aac0 answers_sha256=c5e7fa6941413beda6e84b42c8e7f39fd59e728cd62e8a25d4692ca607b5c39e unknown_commands=0
2026-12-03 14:52:13 UTC  DONE  all conditions hold
```
