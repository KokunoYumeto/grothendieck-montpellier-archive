# How the run worked: Q51_03_51_015

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q51_03_51_015

Page: cote 51, scan 15. Written by tools/done.py from out/progress.log, 2026-12-02 12:05:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 4 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 9 |
| SKELETON | 4 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 8 |
| low | 5 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:39:59 UTC  PLACES  places=17 pictures=7 his=0 placed_by_map=26
2026-12-02 11:41:13 UTC  CROP  P01 P01_c01.jpg scan_box=208,22,456,151 size=700x364
2026-12-02 11:41:14 UTC  CROP  P02 P02_c01.jpg scan_box=235,167,427,252 size=700x310
2026-12-02 11:41:14 UTC  CROP  P04 P04_c01.jpg scan_box=1256,165,1391,258 size=700x482
2026-12-02 11:41:14 UTC  CROP  P05 P05_c01.jpg scan_box=1042,278,1502,388 size=700x167
2026-12-02 11:41:14 UTC  CROP  P08 P08_c01.jpg scan_box=1375,735,1512,841 size=700x542
2026-12-02 11:41:15 UTC  CROP  P13 P13_c01.jpg scan_box=940,1338,1541,1448 size=700x128
2026-12-02 11:41:15 UTC  CROP  P14 P14_c01.jpg scan_box=780,1434,1023,1494 size=700x173
2026-12-02 11:41:15 UTC  CROP  P16 P16_c01.jpg scan_box=1481,1446,1635,1518 size=700x327
2026-12-02 11:41:15 UTC  CROP  P17 P17_c01.jpg scan_box=407,1479,590,1550 size=700x272
2026-12-02 11:41:15 UTC  CROP  P18 P18_c01.jpg scan_box=904,1470,1522,1658 size=700x213
2026-12-02 11:41:16 UTC  CROP  P20 P20_c01.jpg scan_box=200,1873,406,1981 size=700x367
2026-12-02 11:41:16 UTC  CROP  P22 P22_c01.jpg scan_box=716,1950,852,2010 size=700x309
2026-12-02 11:41:16 UTC  CROP  P23 P23_c01.jpg scan_box=745,1999,881,2076 size=700x396
2026-12-02 11:41:16 UTC  CROP  P24 P24_c01.jpg scan_box=459,2050,873,2121 size=700x120
2026-12-02 11:41:16 UTC  CROP  P24 P24_c02.jpg scan_box=865,2042,1176,2115 size=700x164
2026-12-02 11:41:17 UTC  CROP  P25 P25_c01.jpg scan_box=1217,2036,1403,2104 size=700x256
2026-12-02 11:41:17 UTC  CROP  P26 P26_c01.jpg scan_box=1418,2033,1507,2105 size=700x566
2026-12-02 11:41:17 UTC  CROP  P27 P27_c01.jpg scan_box=15,155,278,620 size=396x700 on=page.jpg
2026-12-02 11:42:54 UTC  READINGS  places=17 letters=34 seen_sha256=bddbe9dacf5b5d6e0ce35b4069eace04a013765635fec4f6fa6e1ef2b20e3df6
2026-12-02 11:44:12 UTC  CROP  P27 P27_c02.jpg scan_box=11,372,236,593 size=700x688 on=page.jpg
2026-12-02 11:44:13 UTC  CROP  X01 X01_c01.jpg scan_box=905,618,1163,731 size=700x307 on=G02
2026-12-02 11:46:34 UTC  APPLY  places=17 changed=9 page_sha256=9a81f96cd469d846310eb0f64c030f6484489955e13d957bc52b6f00193e7fd1 answers_sha256=22fa84591df071d718b759d83769be7df13ded5c9e4eb6a3a6fe4bad7aece666 unknown_commands=0
2026-12-02 11:46:34 UTC  DONE  all conditions hold
2026-12-02 12:05:26 UTC  DONE  all conditions hold
```
