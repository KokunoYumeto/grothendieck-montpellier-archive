# How the run worked: Q157x5_03_157-5_016

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_03_157-5_016

Page: cote 157-5, scan 16. Written by tools/done.py from out/progress.log, 2026-12-03 17:19:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:04:27 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=24
2026-12-03 17:05:11 UTC  CROP  P01 P01_c01.jpg scan_box=895,129,993,211 size=700x586
2026-12-03 17:05:11 UTC  CROP  P05 P05_c01.jpg scan_box=213,463,625,562 size=700x168
2026-12-03 17:05:12 UTC  CROP  P07 P07_c01.jpg scan_box=636,711,734,843 size=520x700
2026-12-03 17:05:12 UTC  CROP  P08 P08_c01.jpg scan_box=937,708,1179,854 size=700x422
2026-12-03 17:05:12 UTC  CROP  P12 P12_c01.jpg scan_box=633,949,768,1030 size=700x420
2026-12-03 17:05:13 UTC  CROP  P19 P19_c01.jpg scan_box=1190,1721,1567,1842 size=700x225
2026-12-03 17:05:13 UTC  CROP  P20 P20_c01.jpg scan_box=1009,1919,1164,2021 size=700x461
2026-12-03 17:05:14 UTC  CROP  P20 P20_c02.jpg scan_box=234,1976,323,2078 size=611x700
2026-12-03 17:05:14 UTC  CROP  P21 P21_c01.jpg scan_box=436,2088,532,2169 size=700x591
2026-12-03 17:05:14 UTC  CROP  P23 P23_c01.jpg scan_box=801,1998,908,2080 size=700x536
2026-12-03 17:06:00 UTC  CROP  X01 X01_c01.jpg scan_box=797,468,890,532 size=700x482 on=G01
2026-12-03 17:06:00 UTC  CROP  X02 X02_c01.jpg scan_box=893,543,993,612 size=700x483 on=G02
2026-12-03 17:06:01 UTC  CROP  X03 X03_c01.jpg scan_box=1381,1206,1507,1282 size=700x422 on=G03
2026-12-03 17:06:24 UTC  READINGS  places=9 letters=9 seen_sha256=995e6891056936ef70abc1c181593616ce4947c0df4323a9f75c6cb6462091cb
2026-12-03 17:07:22 UTC  CROP  P18 P18_c01.jpg scan_box=909,1629,1180,1763 size=700x346 on=G03
2026-12-03 17:08:16 UTC  APPLY  places=9 changed=9 page_sha256=7bda1c590adfc0cfdd50af6d7f171b94c6b112310c1432c46cba3fc582b79c9b answers_sha256=d71bbbdb067c721653199d350502a59d008f5dd0662a996e0294dccd5f41426d unknown_commands=0
2026-12-03 17:08:16 UTC  DONE  all conditions hold
2026-12-03 17:19:33 UTC  DONE  all conditions hold
```
