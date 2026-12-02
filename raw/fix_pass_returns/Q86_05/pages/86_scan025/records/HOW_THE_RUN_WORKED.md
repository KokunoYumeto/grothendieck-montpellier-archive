# How the run worked: Q86_05_86_025

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q86_05_86_025

Page: cote 86, scan 25. Written by tools/done.py from out/progress.log, 2026-12-02 12:23:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:38:50 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=27
2026-12-02 11:40:03 UTC  CROP  P01 P01_c01.jpg scan_box=1330,67,1563,174 size=700x321
2026-12-02 11:40:03 UTC  CROP  P03 P03_c01.jpg scan_box=1082,244,1284,378 size=700x464
2026-12-02 11:40:03 UTC  CROP  P04 P04_c01.jpg scan_box=306,416,456,516 size=700x467
2026-12-02 11:40:03 UTC  CROP  P07 P07_c01.jpg scan_box=1246,498,1631,617 size=700x216
2026-12-02 11:40:04 UTC  CROP  P13 P13_c01.jpg scan_box=1279,813,1562,924 size=700x275
2026-12-02 11:40:04 UTC  CROP  P15 P15_c01.jpg scan_box=476,942,736,1035 size=700x250
2026-12-02 11:40:04 UTC  CROP  P21 P21_c01.jpg scan_box=773,1545,1077,1663 size=700x272
2026-12-02 11:40:04 UTC  CROP  P22 P22_c01.jpg scan_box=246,1671,703,1836 size=700x253
2026-12-02 11:40:04 UTC  CROP  P23 P23_c01.jpg scan_box=437,1760,721,1857 size=700x239
2026-12-02 11:40:04 UTC  CROP  P24 P24_c01.jpg scan_box=333,1873,781,1967 size=700x147
2026-12-02 11:40:05 UTC  CROP  P26 P26_c01.jpg scan_box=1203,1993,1314,2075 size=700x517
2026-12-02 11:41:49 UTC  READINGS  places=12 letters=23 seen_sha256=81f91570c86c37c08d5bdcae55b3f6f33f36c55f9131a3314203f26c45bcfac3
2026-12-02 11:44:10 UTC  CROP  P19 P19_c01.jpg scan_box=1165,1206,1458,1305 size=700x237
2026-12-02 11:44:10 UTC  CROP  X01 X01_c01.jpg scan_box=559,1789,867,1873 size=700x191 on=G05
2026-12-02 11:45:51 UTC  APPLY  places=12 changed=9 page_sha256=6725bdce9e05b4bb3ebba4b92a449ef1246691744aa2fb56bd38eef6cb33dacf answers_sha256=9cc6be9572f68c81073da2e2ee1baf9ad00cd7e20fee58bc8ff0fde7ab6a2a7b unknown_commands=0
2026-12-02 11:45:51 UTC  DONE  all conditions hold
2026-12-02 12:23:19 UTC  DONE  all conditions hold
```
