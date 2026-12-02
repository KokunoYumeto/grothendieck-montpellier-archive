# How the run worked: Q73_03_73_017

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q73_03_73_017

Page: cote 73, scan 17. Written by tools/done.py from out/progress.log, 2026-12-02 12:51:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 4 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:23:53 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=9
2026-12-02 12:24:38 UTC  CROP  P01 P01_c01.jpg scan_box=917,20,1165,97 size=700x217
2026-12-02 12:24:39 UTC  CROP  P02 P02_c01.jpg scan_box=356,46,491,134 size=700x456
2026-12-02 12:24:39 UTC  CROP  P03 P03_c01.jpg scan_box=762,586,1233,690 size=700x155
2026-12-02 12:24:39 UTC  CROP  P08 P08_c01.jpg scan_box=1407,526,1493,599 size=700x594 on=G01
2026-12-02 12:24:39 UTC  CROP  P09 P09_c01.jpg scan_box=165,948,387,1059 size=700x350
2026-12-02 12:24:39 UTC  CROP  P10 P10_c01.jpg scan_box=310,1378,645,1468 size=700x188
2026-12-02 12:24:40 UTC  CROP  P11 P11_c01.jpg scan_box=1006,1609,1081,1677 size=700x635 on=G03
2026-12-02 12:24:40 UTC  CROP  P12 P12_c01.jpg scan_box=1072,1603,1132,1665 size=677x700 on=G03
2026-12-02 12:24:40 UTC  CROP  P13 P13_c01.jpg scan_box=1127,1642,1210,1707 size=700x548 on=G03
2026-12-02 12:24:40 UTC  CROP  P16 P16_c01.jpg scan_box=788,1779,1159,1879 size=700x189
2026-12-02 12:24:41 UTC  CROP  P17 P17_c01.jpg scan_box=730,2246,883,2296 size=700x229
2026-12-02 12:25:55 UTC  CROP  P02 P02_c02.jpg scan_box=260,140,397,229 size=700x455
2026-12-02 12:25:55 UTC  CROP  P09 P09_c02.jpg scan_box=294,790,705,895 size=700x179
2026-12-02 12:25:56 UTC  CROP  P10 P10_c02.jpg scan_box=292,1138,472,1245 size=700x416
2026-12-02 12:25:56 UTC  CROP  P16 P16_c02.jpg scan_box=992,1940,1197,2012 size=700x246
2026-12-02 12:26:32 UTC  READINGS  places=11 letters=22 seen_sha256=85e139368673618913556cec77ee54e3967a06abf8debfb8c90786df95a13a8d
2026-12-02 12:27:56 UTC  CROP  P10 P10_c03.jpg scan_box=1153,1160,1224,1211 size=700x503
2026-12-02 12:27:56 UTC  CROP  P14 P14_c01.jpg scan_box=1374,1610,1445,1690 size=621x700 on=G03
2026-12-02 12:29:44 UTC  APPLY  places=11 changed=4 page_sha256=8755b915f22cf5b9ff19f4af657971b496ca0b874885f51d50a3a644985561c3 answers_sha256=44c2f131c59d278f9918b414f6114a80ea36ae7bbb4239d90b7ae7975a80d033 unknown_commands=0
2026-12-02 12:29:44 UTC  DONE  all conditions hold
2026-12-02 12:48:43 UTC  APPLY  places=11 changed=4 page_sha256=8755b915f22cf5b9ff19f4af657971b496ca0b874885f51d50a3a644985561c3 answers_sha256=1862b246f7a5ecf94ad1edefb220f824b6bcbe6a41745fc2c9bbad9d9e440579 unknown_commands=0
2026-12-02 12:48:43 UTC  DONE  all conditions hold
2026-12-02 12:51:29 UTC  DONE  all conditions hold
```
