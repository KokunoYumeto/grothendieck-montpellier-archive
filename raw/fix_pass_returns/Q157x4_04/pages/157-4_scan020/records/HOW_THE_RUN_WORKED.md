# How the run worked: Q157x4_04_157-4_020

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_04_157-4_020

Page: cote 157-4, scan 20. Written by tools/done.py from out/progress.log, 2026-12-03 16:04:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:48:57 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=12
2026-12-03 15:49:51 UTC  CROP  P01 P01_c01.jpg scan_box=302,144,550,234 size=700x254
2026-12-03 15:49:51 UTC  CROP  P04 P04_c01.jpg scan_box=816,701,943,736 size=700x193
2026-12-03 15:49:52 UTC  CROP  P05 P05_c01.jpg scan_box=1554,670,1669,753 size=700x505
2026-12-03 15:49:52 UTC  CROP  P06 P06_c01.jpg scan_box=806,734,1026,796 size=700x197
2026-12-03 15:49:52 UTC  CROP  P06 P06_c02.jpg scan_box=1029,703,1374,798 size=700x193
2026-12-03 15:49:52 UTC  CROP  P07 P07_c01.jpg scan_box=1068,766,1201,817 size=700x268
2026-12-03 15:49:53 UTC  CROP  P08 P08_c01.jpg scan_box=1049,1513,1530,1604 size=700x132
2026-12-03 15:49:53 UTC  CROP  P08 P08_c02.jpg scan_box=277,1603,938,1684 size=700x86
2026-12-03 15:49:53 UTC  CROP  P10 P10_c01.jpg scan_box=925,1620,1229,1735 size=700x265
2026-12-03 15:49:53 UTC  CROP  P11 P11_c01.jpg scan_box=1095,1724,1255,1801 size=700x337
2026-12-03 15:51:13 UTC  READINGS  places=8 letters=8 seen_sha256=19fece2e4d8ec75c98c2e318b0aab55284a7fe7785f066a21e9899c8b5708037
2026-12-03 15:52:41 UTC  CROP  X01 X01_c01.jpg scan_box=910,2043,1208,2117 size=700x174 on=G04
2026-12-03 15:52:41 UTC  CROP  X02 X02_c01.jpg scan_box=1021,1954,1197,2023 size=700x274 on=G04
2026-12-03 15:53:25 UTC  APPLY  places=8 changed=9 page_sha256=04f573ef941d68f27f71fdb8caa3fd1870b713be7aada28621952741439836d9 answers_sha256=1d4867dd576c991a1e555b8521b076e443766e0282bf66b6c282c990478c22ec unknown_commands=0
2026-12-03 15:53:25 UTC  DONE  all conditions hold
2026-12-03 16:04:47 UTC  DONE  all conditions hold
```
