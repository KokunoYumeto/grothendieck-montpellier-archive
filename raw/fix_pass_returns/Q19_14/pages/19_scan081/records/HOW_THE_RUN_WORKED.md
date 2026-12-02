# How the run worked: Q19_14_19_081

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q19_14_19_081

Page: cote 19, scan 81. Written by tools/done.py from out/progress.log, 2026-12-02 09:33:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 7 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 16 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 12 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:17:40 UTC  PLACES  places=23 pictures=3 his=0 placed_by_map=29
2026-12-02 09:20:24 UTC  CROP  P02 P02_c01.jpg scan_box=648,49,718,122 size=671x700
2026-12-02 09:20:24 UTC  CROP  P03 P03_c01.jpg scan_box=1300,49,1536,122 size=700x217
2026-12-02 09:20:25 UTC  CROP  P04 P04_c01.jpg scan_box=396,126,702,240 size=700x261
2026-12-02 09:20:25 UTC  CROP  P04 P04_c02.jpg scan_box=514,226,1143,552 size=700x363
2026-12-02 09:20:25 UTC  CROP  P05 P05_c01.jpg scan_box=1083,537,1624,660 size=700x159
2026-12-02 09:20:25 UTC  CROP  P07 P07_c01.jpg scan_box=686,669,803,770 size=700x604
2026-12-02 09:20:25 UTC  CROP  P08 P08_c01.jpg scan_box=1248,646,1332,739 size=632x700
2026-12-02 09:20:25 UTC  CROP  P09 P09_c01.jpg scan_box=1159,763,1261,861 size=700x673
2026-12-02 09:20:25 UTC  CROP  P10 P10_c01.jpg scan_box=766,902,899,1008 size=700x558
2026-12-02 09:20:26 UTC  CROP  P11 P11_c01.jpg scan_box=1139,882,1327,992 size=700x410
2026-12-02 09:20:26 UTC  CROP  P14 P14_c01.jpg scan_box=270,1176,450,1269 size=700x362
2026-12-02 09:20:26 UTC  CROP  P17 P17_c01.jpg scan_box=845,1173,1500,1294 size=700x129
2026-12-02 09:20:26 UTC  CROP  P18 P18_c01.jpg scan_box=1069,1230,1503,1352 size=700x197
2026-12-02 09:20:26 UTC  CROP  P20 P20_c01.jpg scan_box=719,1513,860,1619 size=700x526
2026-12-02 09:20:26 UTC  CROP  P21 P21_c01.jpg scan_box=1467,1478,1592,1599 size=700x678
2026-12-02 09:20:27 UTC  CROP  P22 P22_c01.jpg scan_box=673,1620,762,1731 size=561x700
2026-12-02 09:20:27 UTC  CROP  P23 P23_c01.jpg scan_box=760,1617,843,1728 size=523x700
2026-12-02 09:20:27 UTC  CROP  P24 P24_c01.jpg scan_box=846,1607,966,1728 size=694x700
2026-12-02 09:20:27 UTC  CROP  P25 P25_c01.jpg scan_box=746,1722,873,1818 size=700x529
2026-12-02 09:20:27 UTC  CROP  P26 P26_c01.jpg scan_box=1436,1672,1626,1772 size=700x368
2026-12-02 09:20:27 UTC  CROP  P28 P28_c01.jpg scan_box=387,2019,743,2123 size=700x204
2026-12-02 09:20:27 UTC  CROP  P29 P29_c01.jpg scan_box=316,2065,945,2145 size=700x89
2026-12-02 09:20:28 UTC  CROP  X01 X01_c01.jpg scan_box=571,1640,671,1716 size=700x532 on=G03
2026-12-02 09:22:56 UTC  READINGS  places=23 letters=44 seen_sha256=d66b6191085329b3916262cff0d741f82ad208fc706403fa44388aa0540c2ee9
2026-12-02 09:24:43 UTC  CROP  X02 X02_c01.jpg scan_box=1230,875,1337,996 size=619x700 on=G02
2026-12-02 09:24:43 UTC  CROP  X03 X03_c01.jpg scan_box=738,1347,1062,1457 size=700x238 on=G03
2026-12-02 09:27:03 UTC  APPLY  places=23 changed=12 page_sha256=8d7f8100ea2483dc34b3a0cfc675889d886c016b406413ad70509f0fcc342b66 answers_sha256=77aa877f50a29e462071e5758befd30efaa506e1087f876af77fdb0de30b687d unknown_commands=0
2026-12-02 09:27:03 UTC  DONE  all conditions hold
2026-12-02 09:30:33 UTC  APPLY  places=23 changed=12 page_sha256=8d7f8100ea2483dc34b3a0cfc675889d886c016b406413ad70509f0fcc342b66 answers_sha256=7754dc83e279e7a035e3b316bf7fa840bb88ac1a659c47fcd755d16323346f64 unknown_commands=0
2026-12-02 09:30:33 UTC  DONE  all conditions hold
2026-12-02 09:33:10 UTC  DONE  all conditions hold
```
