# How the run worked: FIXA15_43_183

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA15_43_183

Page: cote 43, scan 183. Written by tools/done.py from out/progress.log, 2026-12-01 11:20:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 9 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 5 |
| SENSE | 1 |
| SKELETON | 12 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 16 |
| low | 1 |
| medium | 10 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 10:52:21 UTC  PLACES  places=27 pictures=4 his=0 placed_by_map=27
2026-12-01 10:52:35 UTC  CROP  P01 P01_c01.jpg scan_box=240,65,517,168 size=700x260
2026-12-01 10:52:35 UTC  CROP  P02 P02_c01.jpg scan_box=701,57,1138,204 size=700x235
2026-12-01 10:52:35 UTC  CROP  P04 P04_c01.jpg scan_box=456,397,553,478 size=700x585
2026-12-01 10:52:36 UTC  CROP  P05 P05_c01.jpg scan_box=1218,405,1333,481 size=700x463
2026-12-01 10:52:36 UTC  CROP  P07 P07_c01.jpg scan_box=1142,503,1239,566 size=700x455
2026-12-01 10:52:36 UTC  CROP  P08 P08_c01.jpg scan_box=702,589,789,654 size=700x523
2026-12-01 10:52:46 UTC  CROP  P10 P10_c01.jpg scan_box=1018,664,1119,747 size=700x575
2026-12-01 10:52:46 UTC  CROP  P11 P11_c01.jpg scan_box=1260,680,1377,760 size=700x479
2026-12-01 10:52:46 UTC  CROP  P14 P14_c01.jpg scan_box=697,1120,917,1226 size=700x337
2026-12-01 10:52:46 UTC  CROP  P14 P14_c02.jpg scan_box=1118,1138,1328,1242 size=700x347
2026-12-01 10:52:46 UTC  CROP  P16 P16_c01.jpg scan_box=1021,1348,1146,1439 size=700x510
2026-12-01 10:52:46 UTC  CROP  P19 P19_c01.jpg scan_box=1120,1467,1401,1558 size=700x227
2026-12-01 10:52:55 UTC  CROP  P24 P24_c01.jpg scan_box=1175,1832,1357,1909 size=700x296
2026-12-01 10:52:55 UTC  CROP  P20 P20_c01.jpg scan_box=408,1581,483,1683 size=515x700
2026-12-01 10:52:55 UTC  CROP  P12 P12_c01.jpg scan_box=1055,763,1337,832 size=700x171
2026-12-01 10:52:55 UTC  CROP  P21 P21_c01.jpg scan_box=1201,1581,1340,1640 size=700x297
2026-12-01 10:52:55 UTC  CROP  P23 P23_c01.jpg scan_box=1172,1759,1443,1827 size=700x176
2026-12-01 10:52:55 UTC  CROP  P26 P26_c01.jpg scan_box=512,2037,913,2098 size=700x106
2026-12-01 10:53:24 UTC  READINGS  places=27 letters=45 seen_sha256=aca6bdc89497b02f204a6317dc77be63f70d4d41e0d0fe6ce0c270477d22b0ac
2026-12-01 10:54:16 UTC  APPLY  places=27 changed=14 page_sha256=a3139da5cc2a00bab4d8c0ce2e074c805474e529a4c56234607cd39029053a30 answers_sha256=cf028eafc4234517458f8bff792e89a0a3f1d45d651910444aea329fbc27c356 unknown_commands=0
2026-12-01 10:54:26 UTC  DONE  all conditions hold
2026-12-01 11:20:11 UTC  DONE  all conditions hold
```
