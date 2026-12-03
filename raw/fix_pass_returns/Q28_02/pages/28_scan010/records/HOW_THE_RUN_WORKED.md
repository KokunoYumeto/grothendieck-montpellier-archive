# How the run worked: Q28_02_28_010

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q28_02_28_010

Page: cote 28, scan 10. Written by tools/done.py from out/progress.log, 2026-12-03 16:03:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 1 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:35:17 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=19
2026-12-03 15:36:18 UTC  CROP  P03 P03_c01.jpg scan_box=456,180,1327,316 size=700x109
2026-12-03 15:36:18 UTC  CROP  P04 P04_c01.jpg scan_box=237,351,395,451 size=700x443
2026-12-03 15:36:19 UTC  CROP  P06 P06_c01.jpg scan_box=232,450,396,552 size=700x435
2026-12-03 15:36:19 UTC  CROP  P08 P08_c01.jpg scan_box=406,590,641,688 size=700x292
2026-12-03 15:36:19 UTC  CROP  P09 P09_c01.jpg scan_box=305,599,448,749 size=667x700
2026-12-03 15:36:19 UTC  CROP  P10 P10_c01.jpg scan_box=1005,804,1418,951 size=700x249
2026-12-03 15:36:20 UTC  CROP  P11 P11_c01.jpg scan_box=741,1016,1127,1093 size=700x140
2026-12-03 15:36:20 UTC  CROP  P11 P11_c02.jpg scan_box=1123,992,1679,1151 size=700x200
2026-12-03 15:36:20 UTC  CROP  P11 P11_c03.jpg scan_box=847,1145,1679,1282 size=700x115
2026-12-03 15:36:20 UTC  CROP  P11 P11_c04.jpg scan_box=877,1279,1613,1385 size=700x101
2026-12-03 15:36:21 UTC  CROP  P11 P11_c05.jpg scan_box=750,1452,1378,1558 size=700x118
2026-12-03 15:36:21 UTC  CROP  P12 P12_c01.jpg scan_box=1194,1686,1327,1773 size=700x458
2026-12-03 15:36:21 UTC  CROP  P15 P15_c01.jpg scan_box=633,1983,751,2056 size=700x433
2026-12-03 15:36:22 UTC  CROP  P17 P17_c01.jpg scan_box=1447,1968,1631,2055 size=700x331
2026-12-03 15:36:22 UTC  CROP  P19 P19_c01.jpg scan_box=1337,2064,1536,2142 size=700x274
2026-12-03 15:37:59 UTC  READINGS  places=11 letters=21 seen_sha256=3d321a3195c6cf8c4912dcd31c16f3e307ca17be5f8fa77870e26c38ea90c414
2026-12-03 15:39:25 UTC  CROP  P11 P11_c06.jpg scan_box=506,1013,644,1088 size=700x380
2026-12-03 15:39:25 UTC  CROP  X01 X01_c01.jpg scan_box=1510,1670,1655,1754 size=700x406 on=G04
2026-12-03 15:40:48 UTC  APPLY  places=11 changed=4 page_sha256=f56eb76160700eff98c48164edf2de0287d9e4eb95cef59fd95ea3a989b83469 answers_sha256=1611c2ebcf71e72f513adbf15f578dab9084fb07c25249a541d536e4feace9e4 unknown_commands=0
2026-12-03 15:40:48 UTC  DONE  all conditions hold
2026-12-03 15:48:42 UTC  APPLY  places=11 changed=4 page_sha256=f56eb76160700eff98c48164edf2de0287d9e4eb95cef59fd95ea3a989b83469 answers_sha256=1611c2ebcf71e72f513adbf15f578dab9084fb07c25249a541d536e4feace9e4 unknown_commands=0
2026-12-03 15:48:42 UTC  DONE  all conditions hold
2026-12-03 16:03:30 UTC  DONE  all conditions hold
```
