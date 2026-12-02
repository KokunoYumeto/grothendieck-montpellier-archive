# How the run worked: Q44_01_44_005

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q44_01_44_005

Page: cote 44, scan 5. Written by tools/done.py from out/progress.log, 2026-12-02 13:04:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 8 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:52:41 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=10
2026-12-02 12:54:44 UTC  CROP  P01 P01_c01.jpg scan_box=517,38,800,124 size=700x213
2026-12-02 12:54:44 UTC  CROP  P02 P02_c01.jpg scan_box=344,138,537,219 size=700x294
2026-12-02 12:54:45 UTC  CROP  P03 P03_c01.jpg scan_box=404,356,559,426 size=700x316
2026-12-02 12:54:45 UTC  CROP  P04 P04_c01.jpg scan_box=1198,438,1667,505 size=700x100 on=G02
2026-12-02 12:54:45 UTC  CROP  P05 P05_c01.jpg scan_box=1162,556,1495,642 size=700x181
2026-12-02 12:54:46 UTC  CROP  P06 P06_c01.jpg scan_box=691,772,1081,859 size=700x156
2026-12-02 12:54:46 UTC  CROP  P06 P06_c02.jpg scan_box=878,838,1248,939 size=700x191
2026-12-02 12:54:46 UTC  CROP  P06 P06_c03.jpg scan_box=1401,803,1652,913 size=700x307
2026-12-02 12:54:47 UTC  CROP  P06 P06_c04.jpg scan_box=654,973,1152,1054 size=700x114
2026-12-02 12:54:47 UTC  CROP  P06 P06_c05.jpg scan_box=666,1177,1024,1293 size=700x227
2026-12-02 12:54:47 UTC  CROP  P07 P07_c01.jpg scan_box=433,1571,714,1649 size=700x194
2026-12-02 12:54:48 UTC  CROP  P07 P07_c02.jpg scan_box=941,1631,1235,1722 size=700x217
2026-12-02 12:54:48 UTC  CROP  P08 P08_c01.jpg scan_box=657,1772,915,1857 size=700x231 on=G05
2026-12-02 12:54:49 UTC  CROP  P09 P09_c01.jpg scan_box=1028,1826,1573,1925 size=700x127
2026-12-02 12:54:49 UTC  CROP  P09 P09_c02.jpg scan_box=942,1917,1222,2034 size=700x292
2026-12-02 12:54:49 UTC  CROP  P10 P10_c01.jpg scan_box=717,2050,1251,2158 size=700x142
2026-12-02 12:54:49 UTC  CROP  P10 P10_c02.jpg scan_box=1400,2040,1676,2143 size=700x261
2026-12-02 12:54:50 UTC  CROP  P13 P13_c01.jpg scan_box=90,1849,392,1968 size=700x276 on=G05
2026-12-02 12:56:49 UTC  READINGS  places=11 letters=22 seen_sha256=8b52acf1811bf2b0ded1bd761c6e21b7dd68d4d9e32c3f024a05864e627b8879
2026-12-02 13:00:01 UTC  APPLY  places=11 changed=8 page_sha256=3adc5f13f9e5f922559b63375b0b6bfaf97d24107162b2fee91009b6ec41fbb3 answers_sha256=a5149bc58a72e33e7a83293023889de6ce0722d368484113cfa7ba5c710a004b unknown_commands=1
2026-12-02 13:00:01 UTC  DONE  all conditions hold
2026-12-02 13:00:48 UTC  APPLY  places=11 changed=8 page_sha256=17a57c4697de813e2a9a087d693a352bf16ff7ef057b244f3f91a1e31488b8c4 answers_sha256=73f776d3c6b0e0a383089b044ab92490601b44e7fe6c1c952d7c0ef2070be1cd unknown_commands=0
2026-12-02 13:00:48 UTC  DONE  all conditions hold
2026-12-02 13:03:46 UTC  APPLY  places=11 changed=8 page_sha256=17a57c4697de813e2a9a087d693a352bf16ff7ef057b244f3f91a1e31488b8c4 answers_sha256=cae1511f0093d5fa4951133099e5a6abac697d7da3b2324e31f3fc436d364d00 unknown_commands=0
2026-12-02 13:03:47 UTC  DONE  all conditions hold
2026-12-02 13:04:48 UTC  DONE  all conditions hold
```
