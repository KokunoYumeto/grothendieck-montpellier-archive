# How the run worked: Q21_01_21_007

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q21_01_21_007

Page: cote 21, scan 7. Written by tools/done.py from out/progress.log, 2026-12-02 08:57:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 3 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 1 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 12 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:40:01 UTC  PLACES  places=14 pictures=7 his=0 placed_by_map=45
2026-12-02 08:41:28 UTC  CROP  P03 P03_c01.jpg scan_box=802,276,1165,328 size=700x100
2026-12-02 08:41:28 UTC  CROP  P04 P04_c01.jpg scan_box=1299,248,1469,320 size=700x296
2026-12-02 08:41:28 UTC  CROP  P05 P05_c01.jpg scan_box=421,427,699,481 size=700x136
2026-12-02 08:41:28 UTC  CROP  P11 P11_c01.jpg scan_box=542,589,791,649 size=700x169
2026-12-02 08:41:29 UTC  CROP  P11 P11_c02.jpg scan_box=761,590,993,657 size=700x202
2026-12-02 08:41:29 UTC  CROP  P15 P15_c01.jpg scan_box=790,908,1044,968 size=700x165
2026-12-02 08:41:29 UTC  CROP  P19 P19_c01.jpg scan_box=1418,1027,1570,1072 size=700x207 on=G04
2026-12-02 08:41:29 UTC  CROP  P20 P20_c01.jpg scan_box=321,1066,515,1136 size=700x253 on=G04
2026-12-02 08:41:29 UTC  CROP  P21 P21_c01.jpg scan_box=768,1071,967,1130 size=700x208 on=G04
2026-12-02 08:41:29 UTC  CROP  P22 P22_c01.jpg scan_box=667,804,986,873 size=700x151 on=G03
2026-12-02 08:41:30 UTC  CROP  P28 P28_c01.jpg scan_box=1134,1395,1210,1442 size=700x433
2026-12-02 08:41:30 UTC  CROP  P29 P29_c01.jpg scan_box=965,1446,1139,1494 size=700x193
2026-12-02 08:41:30 UTC  CROP  P31 P31_c01.jpg scan_box=278,1496,530,1545 size=700x136
2026-12-02 08:41:30 UTC  CROP  P37 P37_c01.jpg scan_box=1429,1759,1652,1817 size=700x182
2026-12-02 08:41:30 UTC  CROP  P46 P46_c01.jpg scan_box=1414,769,1621,874 size=700x355 on=G03
2026-12-02 08:42:50 UTC  READINGS  places=14 letters=28 seen_sha256=60c0e008c65970bbe0a0bb6d31e92b0481c366595ad1e73920699bc290880d9c
2026-12-02 08:44:27 UTC  CROP  P22 P22_c02.jpg scan_box=767,747,881,808 size=700x375 on=G03
2026-12-02 08:44:27 UTC  CROP  X01 X01_c01.jpg scan_box=400,1016,618,1069 size=700x170 on=G04
2026-12-02 08:45:49 UTC  APPLY  places=14 changed=7 page_sha256=28de53075da3c08d309e33d1eea53217ea9cbd7508ac2f0941d01788d7c318c6 answers_sha256=3e22b8e266935ec44e1f9d8f6b15c6a964317a4e768287239c390c909a81cd7b unknown_commands=0
2026-12-02 08:45:49 UTC  DONE  all conditions hold
2026-12-02 08:54:54 UTC  CROP  P17 P17_c01.jpg scan_box=706,1020,813,1070 size=700x327 on=G04
2026-12-02 08:55:38 UTC  APPLY  places=14 changed=7 page_sha256=28de53075da3c08d309e33d1eea53217ea9cbd7508ac2f0941d01788d7c318c6 answers_sha256=3e22b8e266935ec44e1f9d8f6b15c6a964317a4e768287239c390c909a81cd7b unknown_commands=0
2026-12-02 08:55:38 UTC  DONE  all conditions hold
2026-12-02 08:57:15 UTC  DONE  all conditions hold
```
