# How the run worked: R161x2_01_161-2_040

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run R161x2_01_161-2_040

Page: cote 161-2, scan 40. Written by tools/done.py from out/progress.log, 2026-12-01 18:15:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 3 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 1 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 3 |
| low | 8 |
| medium | 8 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 18:00:19 UTC  PLACES  places=19 pictures=6 his=0 placed_by_map=19
2026-12-01 18:01:25 UTC  CROP  P04 P04_c01.jpg scan_box=380,473,713,576 size=700x217
2026-12-01 18:01:25 UTC  CROP  P04 P04_c02.jpg scan_box=375,561,633,644 size=700x225
2026-12-01 18:01:26 UTC  CROP  P06 P06_c01.jpg scan_box=1257,684,1417,750 size=700x289
2026-12-01 18:01:26 UTC  CROP  P07 P07_c01.jpg scan_box=1263,719,1378,786 size=700x408
2026-12-01 18:01:27 UTC  CROP  P09 P09_c01.jpg scan_box=1055,763,1212,817 size=700x241
2026-12-01 18:01:27 UTC  CROP  P10 P10_c01.jpg scan_box=1254,755,1387,817 size=700x326
2026-12-01 18:01:27 UTC  CROP  P11 P11_c01.jpg scan_box=1068,803,1414,859 size=700x113
2026-12-01 18:01:27 UTC  CROP  P16 P16_c01.jpg scan_box=411,798,702,860 size=700x149
2026-12-01 18:01:28 UTC  CROP  P18 P18_c01.jpg scan_box=1089,914,1288,973 size=700x208
2026-12-01 18:01:28 UTC  CROP  P19 P19_c01.jpg scan_box=1062,970,1305,1024 size=700x156
2026-12-01 18:01:28 UTC  CROP  P20 P20_c01.jpg scan_box=758,988,932,1061 size=700x294
2026-12-01 18:01:28 UTC  CROP  P21 P21_c01.jpg scan_box=1040,1005,1309,1059 size=700x141
2026-12-01 18:01:29 UTC  CROP  P25 P25_c01.jpg scan_box=178,1178,402,1284 size=700x331 on=page.jpg
2026-12-01 18:01:29 UTC  CROP  P32 P32_c01.jpg scan_box=338,1346,537,1493 size=700x517
2026-12-01 18:01:29 UTC  CROP  P34 P34_c01.jpg scan_box=919,1379,1264,1443 size=700x130
2026-12-01 18:01:29 UTC  CROP  P36 P36_c01.jpg scan_box=1048,1454,1386,1515 size=700x126
2026-12-01 18:01:30 UTC  CROP  P39 P39_c01.jpg scan_box=1068,1565,1403,1627 size=700x130
2026-12-01 18:01:30 UTC  CROP  P42 P42_c01.jpg scan_box=936,1643,1388,1705 size=700x96
2026-12-01 18:01:30 UTC  CROP  P48 P48_c01.jpg scan_box=291,1587,606,1675 size=700x196
2026-12-01 18:01:31 UTC  CROP  P49 P49_c01.jpg scan_box=1131,1674,1409,1762 size=700x222
2026-12-01 18:02:28 UTC  READINGS  places=19 letters=38 seen_sha256=bf0b3b680ea2da613558bdc211bf3f76801e1c2c3e7612325f3e464ccb6e47fa
2026-12-01 18:03:45 UTC  CROP  P49 P49_c02.jpg scan_box=146,1683,490,1745 size=700x126
2026-12-01 18:05:16 UTC  APPLY  places=19 changed=5 page_sha256=c8aec267603584fd20c804040f0708aa17272af20b50ff6c8e07c9e12be4c343 answers_sha256=8aba570a59e60755fb12d220bb0c04afaf62536f9ab2c337f85ff1c12223733d unknown_commands=0
2026-12-01 18:05:16 UTC  DONE  all conditions hold
2026-12-01 18:15:02 UTC  DONE  all conditions hold
```
