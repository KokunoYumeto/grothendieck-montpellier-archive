# How the run worked: Q128_01_128_006

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q128_01_128_006

Page: cote 128, scan 6. Written by tools/done.py from out/progress.log, 2026-12-02 13:28:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 4 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:12:57 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=26
2026-12-02 13:15:16 UTC  CROP  P06 P06_c01.jpg scan_box=379,346,562,440 size=700x360
2026-12-02 13:15:16 UTC  CROP  P07 P07_c01.jpg scan_box=597,412,1249,523 size=700x119
2026-12-02 13:15:16 UTC  CROP  P08 P08_c01.jpg scan_box=269,587,875,673 size=700x99 on=G02
2026-12-02 13:15:16 UTC  CROP  P12 P12_c01.jpg scan_box=355,970,533,1110 size=700x551
2026-12-02 13:15:16 UTC  CROP  P16 P16_c01.jpg scan_box=895,1095,1012,1164 size=700x413
2026-12-02 13:15:17 UTC  CROP  P17 P17_c01.jpg scan_box=1069,1071,1348,1150 size=700x198
2026-12-02 13:15:17 UTC  CROP  P19 P19_c01.jpg scan_box=1058,1215,1193,1323 size=700x560
2026-12-02 13:15:17 UTC  CROP  P19 P19_c02.jpg scan_box=1188,1208,1464,1345 size=700x347
2026-12-02 13:15:17 UTC  CROP  P19 P19_c03.jpg scan_box=555,1242,748,1342 size=700x363
2026-12-02 13:15:17 UTC  CROP  P20 P20_c01.jpg scan_box=540,1351,807,1469 size=700x309
2026-12-02 13:15:17 UTC  CROP  P24 P24_c01.jpg scan_box=520,1718,866,1862 size=700x291
2026-12-02 13:15:18 UTC  CROP  P24 P24_c02.jpg scan_box=975,1695,1451,1839 size=700x212
2026-12-02 13:15:18 UTC  CROP  P25 P25_c01.jpg scan_box=620,1847,860,1935 size=700x257
2026-12-02 13:15:18 UTC  CROP  P10 P10_c01.jpg scan_box=995,722,1164,803 size=700x336
2026-12-02 13:15:18 UTC  CROP  X01 X01_c01.jpg scan_box=875,1351,1213,1457 size=700x220 on=G03
2026-12-02 13:17:23 UTC  READINGS  places=13 letters=25 seen_sha256=63aa1ed776a50351845db3982ff9caf7c19c08c47f94e7f916ebfceae86f9404
2026-12-02 13:20:11 UTC  CROP  P24 P24_c03.jpg scan_box=1076,1727,1169,1796 size=700x519
2026-12-02 13:22:57 UTC  READINGS  places=13 letters=25 seen_sha256=135fca32dbb89016b9ca912025fee977663a78622bf4d4eab385db5dd62422ec
2026-12-02 13:22:58 UTC  APPLY  places=13 changed=7 page_sha256=4d393387adb8e3389b1ea46175a768e1b71a02195bd61d9e8cd87f9e75917180 answers_sha256=610629848b4c759016d4c11ba8e82943a1941449a94ded8654a3db87a6eada48 unknown_commands=0
2026-12-02 13:22:58 UTC  DONE  all conditions hold
2026-12-02 13:25:16 UTC  APPLY  places=13 changed=7 page_sha256=4d393387adb8e3389b1ea46175a768e1b71a02195bd61d9e8cd87f9e75917180 answers_sha256=19cba17045e612801e961636e429b1eb1c68ddf83c4497361f18be59d55c2ff7 unknown_commands=0
2026-12-02 13:25:16 UTC  DONE  all conditions hold
2026-12-02 13:28:26 UTC  DONE  all conditions hold
```
