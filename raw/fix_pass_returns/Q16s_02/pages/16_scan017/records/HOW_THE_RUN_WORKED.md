# How the run worked: Q16s_02_16_017

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q16s_02_16_017

Page: cote 16, scan 17. Written by tools/done.py from out/progress.log, 2026-12-02 16:33:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 6 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 2 |
| PLAIN | 1 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 2 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:41:40 UTC  PLACES  places=13 pictures=6 his=0 placed_by_map=25
2026-12-02 15:42:55 UTC  CROP  P06 P06_c01.jpg scan_box=986,726,1312,849 size=700x264
2026-12-02 15:42:56 UTC  CROP  P07 P07_c01.jpg scan_box=1311,860,1539,929 size=700x212
2026-12-02 15:42:56 UTC  CROP  P08 P08_c01.jpg scan_box=265,1105,730,1197 size=700x138
2026-12-02 15:42:56 UTC  CROP  P08 P08_c02.jpg scan_box=969,1066,1391,1160 size=700x156
2026-12-02 15:42:56 UTC  CROP  P09 P09_c01.jpg scan_box=410,1245,558,1315 size=700x331
2026-12-02 15:42:56 UTC  CROP  P13 P13_c01.jpg scan_box=847,1317,987,1379 size=700x310
2026-12-02 15:42:56 UTC  CROP  P15 P15_c01.jpg scan_box=1428,1404,1556,1488 size=700x459
2026-12-02 15:42:57 UTC  CROP  P20 P20_c01.jpg scan_box=1156,1624,1404,1689 size=700x183
2026-12-02 15:42:57 UTC  CROP  P21 P21_c01.jpg scan_box=467,1951,566,2001 size=700x354
2026-12-02 15:42:57 UTC  CROP  P22 P22_c01.jpg scan_box=761,1943,1016,2026 size=700x228
2026-12-02 15:42:57 UTC  CROP  P24 P24_c01.jpg scan_box=356,2079,430,2126 size=700x445
2026-12-02 15:42:57 UTC  CROP  P26 P26_c01.jpg scan_box=1042,708,1280,808 size=700x294 on=G02
2026-12-02 15:42:57 UTC  CROP  P27 P27_c01.jpg scan_box=1084,1347,1546,1435 size=700x133 on=G04
2026-12-02 15:42:58 UTC  CROP  P11 P11_c01.jpg scan_box=1521,1156,1664,1230 size=700x362 on=G04
2026-12-02 15:43:45 UTC  CROP  P13 P13_c02.jpg scan_box=1383,1346,1665,1442 size=700x238
2026-12-02 15:44:49 UTC  READINGS  places=13 letters=15 seen_sha256=aed46d975764124ec73e6d27893f2610fb7b0b2c546867599e75fb8fb533d56a
2026-12-02 15:47:10 UTC  CROP  X01 X01_c01.jpg scan_box=701,2071,841,2120 size=700x245 on=G06
2026-12-02 15:47:10 UTC  CROP  X02 X02_c01.jpg scan_box=1253,1437,1359,1505 size=700x449 on=G04
2026-12-02 15:50:25 UTC  APPLY  places=13 changed=12 page_sha256=c11c370b8bee9883098f3e0c49414d25282b03aaf51abd7a139faaabf520542a answers_sha256=99a4adce7b95101b084f66f60378399e12fba3c3b1809a56706f000dff44b3a5 unknown_commands=0
2026-12-02 15:50:25 UTC  DONE  all conditions hold
2026-12-02 16:32:05 UTC  APPLY  places=13 changed=12 page_sha256=995e3549d4057744e597fdd2236453214f9c4e1ad7774b5b31bde22bf4d3e3df answers_sha256=99a4adce7b95101b084f66f60378399e12fba3c3b1809a56706f000dff44b3a5 unknown_commands=0
2026-12-02 16:32:06 UTC  DONE  all conditions hold
2026-12-02 16:33:00 UTC  DONE  all conditions hold
```
