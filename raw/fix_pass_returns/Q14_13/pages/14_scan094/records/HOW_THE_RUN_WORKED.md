# How the run worked: Q14_13_14_094

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q14_13_14_094

Page: cote 14, scan 94. Written by tools/done.py from out/progress.log, 2026-12-02 13:11:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 8 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 5 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 11 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:44:25 UTC  PLACES  places=16 pictures=4 his=0 placed_by_map=18
2026-12-02 12:46:21 UTC  CROP  P01 P01_c01.jpg scan_box=562,433,627,509 size=599x700
2026-12-02 12:46:21 UTC  CROP  P02 P02_c01.jpg scan_box=654,421,1271,505 size=700x95
2026-12-02 12:46:22 UTC  CROP  P02 P02_c02.jpg scan_box=1253,353,1618,482 size=700x247
2026-12-02 12:46:23 UTC  CROP  P03 P03_c01.jpg scan_box=702,580,911,677 size=700x325
2026-12-02 12:46:24 UTC  CROP  P05 P05_c01.jpg scan_box=1200,725,1458,816 size=700x247
2026-12-02 12:46:24 UTC  CROP  P06 P06_c01.jpg scan_box=349,835,441,929 size=685x700
2026-12-02 12:46:25 UTC  CROP  P07 P07_c01.jpg scan_box=631,858,714,934 size=700x641
2026-12-02 12:46:26 UTC  CROP  P11 P11_c01.jpg scan_box=1008,1125,1122,1204 size=700x485
2026-12-02 12:46:27 UTC  CROP  P12 P12_c01.jpg scan_box=1105,1110,1265,1176 size=700x289
2026-12-02 12:46:28 UTC  CROP  P13 P13_c01.jpg scan_box=600,1261,676,1316 size=700x507
2026-12-02 12:46:29 UTC  CROP  P14 P14_c01.jpg scan_box=1045,1113,1662,1273 size=700x182
2026-12-02 12:46:30 UTC  CROP  P17 P17_c01.jpg scan_box=1072,1664,1599,1770 size=700x141
2026-12-02 12:46:30 UTC  CROP  P18 P18_c01.jpg scan_box=1092,1998,1544,2098 size=700x155
2026-12-02 12:46:48 UTC  CROP  P19 P19_c01.jpg scan_box=797,15,1284,126 size=700x160
2026-12-02 12:46:51 UTC  CROP  P19 P19_c02.jpg scan_box=1272,11,1675,115 size=700x181
2026-12-02 12:46:53 UTC  CROP  P20 P20_c01.jpg scan_box=27,695,317,899 size=700x492 on=G02
2026-12-02 12:46:54 UTC  CROP  P21 P21_c01.jpg scan_box=72,1140,267,1595 size=300x700 on=G03
2026-12-02 12:46:55 UTC  CROP  P21 P21_c02.jpg scan_box=47,1579,262,2123 size=277x700 on=G03
2026-12-02 12:46:57 UTC  CROP  P22 P22_c01.jpg scan_box=41,2059,141,2140 size=700x567 on=G03
2026-12-02 12:50:49 UTC  READINGS  places=16 letters=31 seen_sha256=9a5a4c6cbed0231b1c90faaa6a7562610550f09abb0d5ebc318f6f50aacb372a
2026-12-02 12:57:33 UTC  APPLY  places=16 changed=11 page_sha256=a762f40d59bad45cb37d6cc577067be755af41560a90ffee5540f4441afa4551 answers_sha256=3a8071ec3cb79171c33cfb8cf22237af57bba3848bedd993ef739246be0844e6 unknown_commands=1
2026-12-02 12:57:34 UTC  DONE  all conditions hold
2026-12-02 12:59:26 UTC  APPLY  places=16 changed=11 page_sha256=10c80664ecb15ed1fc4f97d0b550ccc36fc77851722b50c87b3e3faf2fb328c2 answers_sha256=a5cf03e97dd4bd2a63979bef9e5854788c275147278c082d3a2171ac2ef1d7f6 unknown_commands=0
2026-12-02 12:59:27 UTC  DONE  all conditions hold
2026-12-02 13:11:50 UTC  DONE  all conditions hold
```
