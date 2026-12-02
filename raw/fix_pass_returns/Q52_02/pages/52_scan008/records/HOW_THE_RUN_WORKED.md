# How the run worked: Q52_02_52_008

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q52_02_52_008

Page: cote 52, scan 8. Written by tools/done.py from out/progress.log, 2026-12-02 09:49:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PLAIN | 1 |
| SENSE | 3 |
| SKELETON | 5 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 11 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 11 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:05:04 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=27
2026-12-02 09:06:25 UTC  CROP  P01 P01_c01.jpg scan_box=284,111,968,276 size=700x169
2026-12-02 09:06:25 UTC  CROP  P03 P03_c01.jpg scan_box=1205,264,1312,330 size=700x432
2026-12-02 09:06:25 UTC  CROP  P05 P05_c01.jpg scan_box=1350,467,1489,534 size=700x337
2026-12-02 09:06:25 UTC  CROP  P06 P06_c01.jpg scan_box=510,507,863,609 size=700x202
2026-12-02 09:06:26 UTC  CROP  P07 P07_c01.jpg scan_box=329,660,418,724 size=700x503
2026-12-02 09:06:26 UTC  CROP  P09 P09_c01.jpg scan_box=886,650,1355,730 size=700x119
2026-12-02 09:06:26 UTC  CROP  P14 P14_c01.jpg scan_box=889,1079,1222,1149 size=700x147
2026-12-02 09:06:26 UTC  CROP  P15 P15_c01.jpg scan_box=723,1176,1003,1254 size=700x195
2026-12-02 09:06:26 UTC  CROP  P17 P17_c01.jpg scan_box=508,1265,739,1356 size=700x276
2026-12-02 09:06:26 UTC  CROP  P19 P19_c01.jpg scan_box=1392,1387,1595,1465 size=700x269
2026-12-02 09:06:26 UTC  CROP  P20 P20_c01.jpg scan_box=484,1554,1205,1671 size=700x114
2026-12-02 09:06:27 UTC  CROP  P22 P22_c01.jpg scan_box=885,1714,1350,1786 size=700x108
2026-12-02 09:06:27 UTC  CROP  P23 P23_c01.jpg scan_box=684,1860,1026,1932 size=700x147
2026-12-02 09:06:27 UTC  CROP  P24 P24_c01.jpg scan_box=355,1945,787,2013 size=700x110
2026-12-02 09:06:27 UTC  CROP  P27 P27_c01.jpg scan_box=1211,2019,1431,2087 size=700x216
2026-12-02 09:07:12 UTC  CROP  P03 P03_c02.jpg scan_box=1087,191,1633,281 size=700x115
2026-12-02 09:08:03 UTC  READINGS  places=17 letters=34 seen_sha256=2df2e879e7d59dea0be4e76a15bd9f1622f11ce49faee3e9dbdab4cbdbd84d74
2026-12-02 09:09:48 UTC  CROP  P03 P03_c03.jpg scan_box=1500,148,1673,271 size=700x498 on=page.jpg
2026-12-02 09:09:49 UTC  CROP  P23 P23_c02.jpg scan_box=684,1856,782,1929 size=700x521
2026-12-02 09:11:57 UTC  CROP  P18 P18_c01.jpg scan_box=625,1396,748,1501 size=700x598 on=G03
2026-12-02 09:11:57 UTC  CROP  P26 P26_c01.jpg scan_box=817,2023,950,2109 size=700x453 on=G05
2026-12-02 09:13:28 UTC  APPLY  places=17 changed=4 page_sha256=a095530fc645d48c24a798e6b45ac166c626d9d0e37993cb25a0df4930db104a answers_sha256=47e91bf299d04007cfcce09a5a1e6867e46e701a46809a2126a03a9437834386 unknown_commands=0
2026-12-02 09:13:28 UTC  DONE  all conditions hold
2026-12-02 09:49:57 UTC  DONE  all conditions hold
```
