# How the run worked: Q73_05_73_027

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q73_05_73_027

Page: cote 73, scan 27. Written by tools/done.py from out/progress.log, 2026-12-02 09:27:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 5 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SENSE | 3 |
| SKELETON | 7 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 15 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 12 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:51:38 UTC  PLACES  places=23 pictures=6 his=0 placed_by_map=32
2026-12-02 08:53:37 UTC  CROP  P02 P02_c01.jpg scan_box=263,190,348,249 size=700x486
2026-12-02 08:53:37 UTC  CROP  P04 P04_c01.jpg scan_box=1131,192,1287,291 size=700x444
2026-12-02 08:53:37 UTC  CROP  P05 P05_c01.jpg scan_box=381,274,641,342 size=700x183
2026-12-02 08:53:38 UTC  CROP  P07 P07_c01.jpg scan_box=940,371,1255,458 size=700x193
2026-12-02 08:53:38 UTC  CROP  P10 P10_c01.jpg scan_box=648,684,1082,765 size=700x131
2026-12-02 08:53:38 UTC  CROP  P11 P11_c01.jpg scan_box=260,803,351,885 size=700x631
2026-12-02 08:53:38 UTC  CROP  P12 P12_c01.jpg scan_box=665,739,1148,850 size=700x161
2026-12-02 08:53:38 UTC  CROP  P13 P13_c01.jpg scan_box=510,852,590,924 size=700x630
2026-12-02 08:53:38 UTC  CROP  P14 P14_c01.jpg scan_box=559,831,1073,919 size=700x120
2026-12-02 08:53:38 UTC  CROP  P16 P16_c01.jpg scan_box=1084,898,1255,970 size=700x295
2026-12-02 08:53:39 UTC  CROP  P17 P17_c01.jpg scan_box=258,1006,339,1102 size=591x700
2026-12-02 08:53:39 UTC  CROP  P18 P18_c01.jpg scan_box=855,1005,1227,1099 size=700x177
2026-12-02 08:53:39 UTC  CROP  P22 P22_c01.jpg scan_box=1047,1321,1312,1418 size=700x256
2026-12-02 08:53:39 UTC  CROP  P24 P24_c01.jpg scan_box=1114,1420,1435,1505 size=700x185
2026-12-02 08:53:39 UTC  CROP  P26 P26_c01.jpg scan_box=884,1643,1290,1727 size=700x145
2026-12-02 08:53:39 UTC  CROP  P28 P28_c01.jpg scan_box=785,1746,1004,1811 size=700x208
2026-12-02 08:53:40 UTC  CROP  P29 P29_c01.jpg scan_box=309,1866,465,1938 size=700x323
2026-12-02 08:53:40 UTC  CROP  P31 P31_c01.jpg scan_box=316,1919,573,2031 size=700x305
2026-12-02 08:53:40 UTC  CROP  P31 P31_c02.jpg scan_box=703,2094,1046,2170 size=700x155
2026-12-02 08:53:40 UTC  CROP  P32 P32_c01.jpg scan_box=1032,2184,1521,2341 size=700x225
2026-12-02 08:53:40 UTC  CROP  P33 P33_c01.jpg scan_box=435,18,756,82 size=700x140 on=G01
2026-12-02 08:53:40 UTC  CROP  P34 P34_c01.jpg scan_box=28,729,316,980 size=700x610
2026-12-02 08:54:50 UTC  CROP  P12 P12_c02.jpg scan_box=368,797,926,880 size=700x104
2026-12-02 08:54:50 UTC  CROP  P26 P26_c02.jpg scan_box=1264,1599,1660,1752 size=700x270 on=page.jpg
2026-12-02 08:54:51 UTC  CROP  P31 P31_c03.jpg scan_box=1261,2081,1488,2169 size=700x271
2026-12-02 08:55:40 UTC  READINGS  places=23 letters=44 seen_sha256=34c3b1adabbc349c96a4cfe53b17e74f34c5eb49a25e8ee08c3d5ac8f94f6199
2026-12-02 08:58:05 UTC  CROP  P14 P14_c02.jpg scan_box=247,921,590,989 size=700x139
2026-12-02 08:59:58 UTC  APPLY  places=23 changed=9 page_sha256=10eb0c9f4165421b107f0b74d0538fc2547cdf97d88f8e9555e664999cb6098b answers_sha256=2f7b026f936a9c576ab8d26de81e553b9239f41da760386c3feb268c6f8ba970 unknown_commands=0
2026-12-02 08:59:58 UTC  DONE  all conditions hold
2026-12-02 09:27:33 UTC  DONE  all conditions hold
```
