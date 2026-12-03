# How the run worked: Q29_05_29_199

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_05_29_199

Page: cote 29, scan 199. Written by tools/done.py from out/progress.log, 2026-12-03 09:24:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 1 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 17 |
| mine | 3 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 4 |
| SKELETON | 4 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 19 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 14 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 09:05:50 UTC  PLACES  places=21 pictures=4 his=1 placed_by_map=39
2026-12-03 09:07:19 UTC  CROP  P07 P07_c01.jpg scan_box=1392,299,1472,371 size=700x630
2026-12-03 09:07:19 UTC  CROP  P08 P08_c01.jpg scan_box=1478,311,1649,382 size=700x291
2026-12-03 09:07:19 UTC  CROP  P11 P11_c01.jpg scan_box=549,559,668,612 size=700x312
2026-12-03 09:07:19 UTC  CROP  P16 P16_c01.jpg scan_box=598,697,1122,798 size=700x135
2026-12-03 09:07:19 UTC  CROP  P17 P17_c01.jpg scan_box=1439,682,1545,755 size=700x482
2026-12-03 09:07:19 UTC  CROP  P18 P18_c01.jpg scan_box=1431,828,1649,912 size=700x270
2026-12-03 09:07:19 UTC  CROP  P19 P19_c01.jpg scan_box=1048,956,1182,1030 size=700x387
2026-12-03 09:07:20 UTC  CROP  P20 P20_c01.jpg scan_box=472,1074,791,1169 size=700x208
2026-12-03 09:07:20 UTC  CROP  P22 P22_c01.jpg scan_box=1475,1016,1665,1105 size=700x328
2026-12-03 09:07:20 UTC  CROP  P23 P23_c01.jpg scan_box=1379,1190,1593,1280 size=700x294
2026-12-03 09:07:20 UTC  CROP  P26 P26_c01.jpg scan_box=995,1460,1577,1568 size=700x130
2026-12-03 09:07:20 UTC  CROP  P27 P27_c01.jpg scan_box=257,1581,595,1676 size=700x197
2026-12-03 09:07:20 UTC  CROP  P30 P30_c01.jpg scan_box=1324,1606,1665,1697 size=700x187
2026-12-03 09:07:20 UTC  CROP  P31 P31_c01.jpg scan_box=470,1746,582,1843 size=700x606
2026-12-03 09:07:21 UTC  CROP  P32 P32_c01.jpg scan_box=724,1717,972,1803 size=700x243
2026-12-03 09:07:21 UTC  CROP  P36 P36_c01.jpg scan_box=808,1939,1173,2044 size=700x201
2026-12-03 09:07:21 UTC  CROP  P37 P37_c01.jpg scan_box=1317,1931,1656,2012 size=700x167
2026-12-03 09:07:21 UTC  CROP  P06 P06_c01.jpg scan_box=652,306,732,386 size=700x700
2026-12-03 09:07:21 UTC  CROP  P12 P12_c01.jpg scan_box=877,534,1064,608 size=700x277
2026-12-03 09:07:21 UTC  CROP  P29 P29_c01.jpg scan_box=880,1645,987,1741 size=700x628
2026-12-03 09:08:52 UTC  READINGS  places=21 letters=41 seen_sha256=22d4a8f7694a039c56f79bc52cd882e7550829d9818d239bd68637e9395d793a
2026-12-03 09:10:10 UTC  CROP  P02 P02_c01.jpg scan_box=281,147,369,209 size=700x493
2026-12-03 09:10:10 UTC  CROP  P15 P15_c01.jpg scan_box=1207,593,1686,693 size=700x146
2026-12-03 09:10:10 UTC  CROP  P03 P03_c01.jpg scan_box=1031,136,1327,217 size=700x192
2026-12-03 09:12:48 UTC  APPLY  places=21 changed=5 page_sha256=d61e50cb301e75e9430b766509fd9b13792a6d57e46054cc083180f279f7400c answers_sha256=1e0edcd7f7c762b0db348d78baf491e73f3e5f05640b5fe949ca6a92f3329af7 unknown_commands=0
2026-12-03 09:12:48 UTC  DONE  all conditions hold
2026-12-03 09:14:58 UTC  APPLY  places=21 changed=5 page_sha256=d61e50cb301e75e9430b766509fd9b13792a6d57e46054cc083180f279f7400c answers_sha256=914678f47400aa252ccc49f497ad1cb4c41f85428644c590375a750358e271e8 unknown_commands=0
2026-12-03 09:14:58 UTC  DONE  all conditions hold
2026-12-03 09:24:36 UTC  DONE  all conditions hold
```
