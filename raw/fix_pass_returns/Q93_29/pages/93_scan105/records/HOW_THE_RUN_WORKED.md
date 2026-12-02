# How the run worked: Q93_29_93_105

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_29_93_105

Page: cote 93, scan 105. Written by tools/done.py from out/progress.log, 2026-12-02 09:48:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 7 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 14 |
| low | 3 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 13 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:43:31 UTC  PLACES  places=23 pictures=5 his=0 placed_by_map=25
2026-12-02 08:44:56 UTC  CROP  P01 P01_c01.jpg scan_box=1074,44,1253,92 size=700x188
2026-12-02 08:44:56 UTC  CROP  P02 P02_c01.jpg scan_box=1211,80,1470,134 size=700x146
2026-12-02 08:44:56 UTC  CROP  P03 P03_c01.jpg scan_box=730,214,918,280 size=700x246
2026-12-02 08:44:56 UTC  CROP  P06 P06_c01.jpg scan_box=973,422,1495,506 size=700x113
2026-12-02 08:44:57 UTC  CROP  P07 P07_c01.jpg scan_box=1217,513,1490,565 size=700x133
2026-12-02 08:44:57 UTC  CROP  P08 P08_c01.jpg scan_box=715,534,935,605 size=700x226
2026-12-02 08:44:57 UTC  CROP  P09 P09_c01.jpg scan_box=989,551,1419,611 size=700x98
2026-12-02 08:44:57 UTC  CROP  P10 P10_c01.jpg scan_box=886,623,1004,705 size=700x486
2026-12-02 08:44:57 UTC  CROP  P11 P11_c01.jpg scan_box=318,740,753,802 size=700x100
2026-12-02 08:44:58 UTC  CROP  P12 P12_c01.jpg scan_box=629,1180,937,1271 size=700x207
2026-12-02 08:44:58 UTC  CROP  P12 P12_c02.jpg scan_box=628,810,831,875 size=700x224 on=G03
2026-12-02 08:44:58 UTC  CROP  P13 P13_c01.jpg scan_box=228,906,508,991 size=700x212
2026-12-02 08:44:58 UTC  CROP  P14 P14_c01.jpg scan_box=845,861,1203,985 size=700x242
2026-12-02 08:44:58 UTC  CROP  P14 P14_c02.jpg scan_box=1253,856,1420,938 size=700x344
2026-12-02 08:44:58 UTC  CROP  P16 P16_c01.jpg scan_box=133,1408,333,1481 size=700x256
2026-12-02 08:44:59 UTC  CROP  P17 P17_c01.jpg scan_box=108,1510,504,1589 size=700x140
2026-12-02 08:44:59 UTC  CROP  P18 P18_c01.jpg scan_box=474,1604,596,1673 size=700x396
2026-12-02 08:44:59 UTC  CROP  P19 P19_c01.jpg scan_box=135,1721,398,1787 size=700x176
2026-12-02 08:44:59 UTC  CROP  P20 P20_c01.jpg scan_box=101,1786,324,1880 size=700x295
2026-12-02 08:44:59 UTC  CROP  P21 P21_c01.jpg scan_box=90,1888,323,1938 size=700x150
2026-12-02 08:44:59 UTC  CROP  P22 P22_c01.jpg scan_box=384,1860,618,1926 size=700x197
2026-12-02 08:45:00 UTC  CROP  P23 P23_c01.jpg scan_box=113,1926,357,1990 size=700x184
2026-12-02 08:45:00 UTC  CROP  P24 P24_c01.jpg scan_box=118,2015,369,2060 size=700x125
2026-12-02 08:45:00 UTC  CROP  P25 P25_c01.jpg scan_box=135,2042,689,2120 size=700x99
2026-12-02 08:45:00 UTC  CROP  P26 P26_c01.jpg scan_box=1374,7,1489,92 size=700x517
2026-12-02 08:45:52 UTC  CROP  P12 P12_c03.jpg scan_box=763,735,1097,811 size=700x159
2026-12-02 08:45:52 UTC  CROP  P26 P26_c02.jpg scan_box=874,1978,1269,2141 size=700x289 on=G04
2026-12-02 08:47:20 UTC  READINGS  places=23 letters=44 seen_sha256=f048f2dae4f716f6da6c28596ab72fa36917f965f5f0e80c9a46fac46bc47205
2026-12-02 08:48:14 UTC  CROP  P07 P07_c02.jpg scan_box=710,504,1322,580 size=700x87 on=G01
2026-12-02 08:48:14 UTC  CROP  P14 P14_c03.jpg scan_box=804,983,1065,1074 size=700x244
2026-12-02 08:48:14 UTC  CROP  P26 P26_c03.jpg scan_box=609,1628,814,1698 size=700x239 on=G04
2026-12-02 08:53:09 UTC  APPLY  places=23 changed=10 page_sha256=5272514e8e6acc0f12f411e83c550605533e593f94c55e84ecc927789966e103 answers_sha256=cd75a196a5c2b54865763580284e924b0b14e56763e2d07b86b671765f70b860 unknown_commands=0
2026-12-02 08:53:09 UTC  DONE  all conditions hold
2026-12-02 09:32:34 UTC  APPLY  places=23 changed=10 page_sha256=5272514e8e6acc0f12f411e83c550605533e593f94c55e84ecc927789966e103 answers_sha256=cd75a196a5c2b54865763580284e924b0b14e56763e2d07b86b671765f70b860 unknown_commands=0
2026-12-02 09:32:34 UTC  DONE  all conditions hold
2026-12-02 09:33:46 UTC  CROP  X01 X01_c01.jpg scan_box=580,654,687,742 size=700x576 on=G01
2026-12-02 09:34:43 UTC  DONE-NOT-YET  1 missing
2026-12-02 09:34:56 UTC  APPLY  places=23 changed=10 page_sha256=5272514e8e6acc0f12f411e83c550605533e593f94c55e84ecc927789966e103 answers_sha256=cd75a196a5c2b54865763580284e924b0b14e56763e2d07b86b671765f70b860 unknown_commands=0
2026-12-02 09:34:57 UTC  DONE  all conditions hold
2026-12-02 09:48:11 UTC  DONE  all conditions hold
```
