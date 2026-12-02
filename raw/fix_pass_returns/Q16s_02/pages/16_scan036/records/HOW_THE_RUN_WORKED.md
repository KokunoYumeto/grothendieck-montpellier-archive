# How the run worked: Q16s_02_16_036

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q16s_02_16_036

Page: cote 16, scan 36. Written by tools/done.py from out/progress.log, 2026-12-02 16:33:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| STROKE | 1 |

| confidence | places |
|---|---|
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 16:00:25 UTC  PLACES  places=6 pictures=5 his=0 placed_by_map=16
2026-12-02 16:01:05 UTC  CROP  P05 P05_c01.jpg scan_box=1263,708,1510,761 size=700x150
2026-12-02 16:01:06 UTC  CROP  P06 P06_c01.jpg scan_box=700,886,1089,997 size=700x200
2026-12-02 16:01:06 UTC  CROP  P07 P07_c01.jpg scan_box=946,1013,1375,1112 size=700x162
2026-12-02 16:01:06 UTC  CROP  P08 P08_c01.jpg scan_box=760,1208,1336,1326 size=700x143
2026-12-02 16:01:06 UTC  CROP  P16 P16_c01.jpg scan_box=845,2085,1366,2209 size=700x167
2026-12-02 16:01:06 UTC  CROP  P17 P17_c01.jpg scan_box=16,1799,266,1946 size=700x412 on=G05
2026-12-02 16:01:06 UTC  CROP  X01 X01_c01.jpg scan_box=1458,531,1662,625 size=700x323 on=G02
2026-12-02 16:01:07 UTC  CROP  X02 X02_c01.jpg scan_box=992,1682,1554,1768 size=700x107 on=G05
2026-12-02 16:02:27 UTC  READINGS  places=6 letters=6 seen_sha256=dcd31460da6df4ae37ddacd88cd04b32446c4e6aa6f1180fe11dc12dd44017c4
2026-12-02 16:04:16 UTC  APPLY  places=6 changed=2 page_sha256=871e2c0d5c3039d22f588d24ac8f5220b8e45adbb617cdfd0a8bbc5d2d37ca36 answers_sha256=32a2923253fe85c43a328e350c71a0be61e89df6cf23d3abea47104e8f673893 unknown_commands=1
2026-12-02 16:04:16 UTC  DONE  all conditions hold
2026-12-02 16:32:06 UTC  APPLY  places=6 changed=2 page_sha256=a60a94458da50b33e80582cd2b091d54c0c74a0f3ec8446086ff135510a4af52 answers_sha256=bcd108aed0bb4e014ee5aec9e801fad41d6f993fa3f7e1f826e5631de6f2cbc7 unknown_commands=0
2026-12-02 16:32:06 UTC  DONE  all conditions hold
2026-12-02 16:33:01 UTC  DONE  all conditions hold
```
