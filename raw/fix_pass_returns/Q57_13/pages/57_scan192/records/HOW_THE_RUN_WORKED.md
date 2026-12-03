# How the run worked: Q57_13_57_192

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_13_57_192

Page: cote 57, scan 192. Written by tools/done.py from out/progress.log, 2026-12-03 16:00:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 15 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:29:14 UTC  PLACES  places=17 pictures=4 his=0 placed_by_map=21
2026-12-03 15:30:39 UTC  CROP  P01 P01_c01.jpg scan_box=727,111,840,194 size=700x514
2026-12-03 15:30:39 UTC  CROP  P02 P02_c01.jpg scan_box=1008,104,1242,175 size=700x212
2026-12-03 15:30:39 UTC  CROP  P03 P03_c01.jpg scan_box=690,201,975,262 size=700x150
2026-12-03 15:30:40 UTC  CROP  P04 P04_c01.jpg scan_box=164,257,455,384 size=700x305
2026-12-03 15:30:40 UTC  CROP  P05 P05_c01.jpg scan_box=778,396,935,490 size=700x419
2026-12-03 15:30:40 UTC  CROP  P06 P06_c01.jpg scan_box=434,491,597,575 size=700x361
2026-12-03 15:30:40 UTC  CROP  P09 P09_c01.jpg scan_box=807,817,1226,899 size=700x137
2026-12-03 15:30:40 UTC  CROP  P09 P09_c02.jpg scan_box=1333,823,1506,918 size=700x384
2026-12-03 15:30:41 UTC  CROP  P10 P10_c01.jpg scan_box=585,941,669,1005 size=700x533
2026-12-03 15:30:41 UTC  CROP  P12 P12_c01.jpg scan_box=618,1042,1046,1132 size=700x147
2026-12-03 15:30:41 UTC  CROP  P13 P13_c01.jpg scan_box=1161,1131,1532,1220 size=700x168
2026-12-03 15:30:41 UTC  CROP  P17 P17_c01.jpg scan_box=1430,1744,1673,1825 size=700x233
2026-12-03 15:30:42 UTC  CROP  P18 P18_c01.jpg scan_box=453,1797,858,1852 size=700x95
2026-12-03 15:30:42 UTC  CROP  P19 P19_c01.jpg scan_box=871,1768,1050,1874 size=700x415
2026-12-03 15:30:43 UTC  CROP  P20 P20_c01.jpg scan_box=1069,1896,1239,1956 size=700x247
2026-12-03 15:30:43 UTC  CROP  P21 P21_c01.jpg scan_box=793,2071,1068,2137 size=700x168
2026-12-03 15:30:43 UTC  CROP  P22 P22_c01.jpg scan_box=42,243,547,379 size=700x189 on=page.jpg
2026-12-03 15:30:43 UTC  CROP  P23 P23_c01.jpg scan_box=65,1927,306,2144 size=700x630 on=page.jpg
2026-12-03 15:32:21 UTC  CROP  P01 P01_c02.jpg scan_box=516,107,824,188 size=700x184
2026-12-03 15:32:21 UTC  CROP  P18 P18_c02.jpg scan_box=570,1796,844,1848 size=700x133
2026-12-03 15:32:21 UTC  CROP  P17 P17_c02.jpg scan_box=456,1755,1089,1807 size=700x58
2026-12-03 15:32:22 UTC  CROP  P18 P18_c03.jpg scan_box=311,1792,850,1856 size=700x83
2026-12-03 15:32:22 UTC  CROP  P22 P22_c02.jpg scan_box=69,1931,295,2137 size=700x638 on=page.jpg
2026-12-03 15:33:00 UTC  READINGS  places=17 letters=34 seen_sha256=f30cbbd30b0f5892af906d03233478a0690bc5c8b1e0dda6c9f53f593d208168
2026-12-03 15:34:44 UTC  CROP  P17 P17_c03.jpg scan_box=1125,1746,1371,1814 size=700x193
2026-12-03 15:34:44 UTC  CROP  P23 P23_c02.jpg scan_box=42,243,547,379 size=700x189 on=page.jpg
2026-12-03 15:34:44 UTC  CROP  X01 X01_c01.jpg scan_box=234,105,502,205 size=700x261 on=G01
2026-12-03 15:36:05 UTC  APPLY  places=17 changed=9 page_sha256=b55edc7476f7d48548556af843ecc7eff0a6fd25420f4d2678b6f5aea5a154bd answers_sha256=9e88e8f187eb8c6118c6a6bac2dee38e3b17b3ee7fe8dd0459ebb3d902cdae13 unknown_commands=0
2026-12-03 15:36:05 UTC  DONE  all conditions hold
2026-12-03 16:00:49 UTC  DONE  all conditions hold
```
