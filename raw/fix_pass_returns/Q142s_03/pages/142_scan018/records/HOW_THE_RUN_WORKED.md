# How the run worked: Q142s_03_142_018

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q142s_03_142_018

Page: cote 142, scan 18. Written by tools/done.py from out/progress.log, 2026-12-02 15:45:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 1 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 5 |
| open | 1 |

| decided by | places |
|---|---|
| HIS | 1 |
| INK | 1 |
| PAGE | 1 |
| SENSE | 3 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 3 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:40:27 UTC  PLACES  places=9 pictures=3 his=1 placed_by_map=13
2026-12-02 15:41:32 UTC  CROP  P01 P01_c01.jpg scan_box=910,194,1079,263 size=700x286
2026-12-02 15:41:33 UTC  CROP  P02 P02_c01.jpg scan_box=448,280,823,401 size=700x226
2026-12-02 15:41:33 UTC  CROP  P03 P03_c01.jpg scan_box=534,743,1017,874 size=700x190
2026-12-02 15:41:34 UTC  CROP  P06 P06_c01.jpg scan_box=1246,1740,1641,1860 size=700x213
2026-12-02 15:41:34 UTC  CROP  P07 P07_c01.jpg scan_box=717,1888,938,1979 size=700x288
2026-12-02 15:41:34 UTC  CROP  P08 P08_c01.jpg scan_box=980,1855,1217,1954 size=700x292
2026-12-02 15:41:35 UTC  CROP  P11 P11_c01.jpg scan_box=614,2264,742,2338 size=700x405
2026-12-02 15:41:35 UTC  CROP  P12 P12_c01.jpg scan_box=1031,2210,1266,2287 size=700x229
2026-12-02 15:41:51 UTC  CROP  P12 P12_c02.jpg scan_box=1210,2203,1628,2307 size=700x174
2026-12-02 15:42:48 UTC  READINGS  places=9 letters=14 seen_sha256=92778d8398ea403b5b728499ead65d24829b647a589c71820b70440e4cd9f6de
2026-12-02 15:43:24 UTC  CROP  X01 X01_c01.jpg scan_box=1022,1754,1484,1876 size=700x185 on=G03
2026-12-02 15:43:25 UTC  CROP  X02 X02_c01.jpg scan_box=1422,2210,1492,2285 size=653x700 on=G03
2026-12-02 15:45:02 UTC  APPLY  places=9 changed=7 page_sha256=3c7c1113cb68bf1d86364d8b1c9028b4707f3dc1ff34d349f5b9fab9447e188b answers_sha256=6e6dcd20d5014bbf4f51a963f38b828683bf03d33a7eccc17e65597cd1f7173a unknown_commands=0
2026-12-02 15:45:02 UTC  DONE  all conditions hold
```
