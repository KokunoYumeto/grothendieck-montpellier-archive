# How the run worked: P70_10_70_109

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P70_10_70_109

Page: cote 70, scan 109. Written by tools/done.py from out/progress.log, 2026-12-02 08:17:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 5 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SKELETON | 4 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 14 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-01 18:44:21 UTC  PLACES  places=20 pictures=6 his=0 placed_by_map=26
2026-12-02 07:57:48 UTC  CROP  P01 P01_c01.jpg scan_box=1127,72,1307,147 size=700x292
2026-12-02 07:57:48 UTC  CROP  P04 P04_c01.jpg scan_box=456,334,644,454 size=700x447
2026-12-02 07:57:48 UTC  CROP  P06 P06_c01.jpg scan_box=1161,452,1351,528 size=700x280
2026-12-02 07:57:48 UTC  CROP  P07 P07_c01.jpg scan_box=577,507,821,656 size=700x427 on=G02
2026-12-02 07:57:49 UTC  CROP  P07 P07_c02.jpg scan_box=1251,530,1414,620 size=700x387 on=G02
2026-12-02 07:57:49 UTC  CROP  P09 P09_c01.jpg scan_box=1041,607,1243,669 size=700x215
2026-12-02 07:57:49 UTC  CROP  P10 P10_c01.jpg scan_box=1294,602,1550,662 size=700x164
2026-12-02 07:57:49 UTC  CROP  P11 P11_c01.jpg scan_box=1102,638,1629,737 size=700x131
2026-12-02 07:57:49 UTC  CROP  P11 P11_c02.jpg scan_box=697,741,888,808 size=700x246
2026-12-02 07:57:49 UTC  CROP  P12 P12_c01.jpg scan_box=267,714,870,781 size=700x78
2026-12-02 07:57:49 UTC  CROP  P13 P13_c01.jpg scan_box=291,813,861,892 size=700x97
2026-12-02 07:57:49 UTC  CROP  P16 P16_c01.jpg scan_box=1254,1001,1333,1062 size=700x541
2026-12-02 07:58:19 UTC  CROP  P17 P17_c01.jpg scan_box=1396,997,1589,1073 size=700x276
2026-12-02 07:58:19 UTC  CROP  P18 P18_c01.jpg scan_box=699,1093,855,1152 size=700x265
2026-12-02 07:58:19 UTC  CROP  P19 P19_c01.jpg scan_box=296,1165,651,1260 size=700x187
2026-12-02 07:58:19 UTC  CROP  P20 P20_c01.jpg scan_box=311,1646,803,1722 size=700x108
2026-12-02 07:58:20 UTC  CROP  P20 P20_c02.jpg scan_box=336,1749,628,1833 size=700x201
2026-12-02 07:58:20 UTC  CROP  P21 P21_c01.jpg scan_box=1061,1785,1299,1843 size=700x171
2026-12-02 07:58:20 UTC  CROP  P21 P21_c02.jpg scan_box=378,1934,765,2023 size=700x161
2026-12-02 07:58:20 UTC  CROP  P22 P22_c01.jpg scan_box=919,1944,1368,2016 size=700x112
2026-12-02 07:58:20 UTC  CROP  P23 P23_c01.jpg scan_box=376,2049,474,2169 size=572x700
2026-12-02 07:58:20 UTC  CROP  P24 P24_c01.jpg scan_box=652,2086,1015,2202 size=700x224
2026-12-02 07:58:20 UTC  CROP  P25 P25_c01.jpg scan_box=1180,2108,1471,2186 size=700x188
2026-12-02 07:58:21 UTC  CROP  P26 P26_c01.jpg scan_box=390,2275,982,2355 size=700x95
2026-12-02 07:59:28 UTC  READINGS  places=20 letters=39 seen_sha256=c6a0075b8f3f1f899c5bf6719dc4140cb5dfaa32a8cc5b1abcba1fa2a7910dd1
2026-12-02 08:04:02 UTC  APPLY  places=20 changed=10 page_sha256=30af0841084af9135e8a5e77afca85adfbf7d244bcf88a9966ea73ba1f0518bc answers_sha256=1f1311fba7751262c8c6df888f7b6811727cd776a879a113515f49e3db0432a0 unknown_commands=0
2026-12-02 08:04:02 UTC  DONE  all conditions hold
2026-12-02 08:17:31 UTC  DONE  all conditions hold
```
