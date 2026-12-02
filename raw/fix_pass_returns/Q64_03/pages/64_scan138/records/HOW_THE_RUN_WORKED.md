# How the run worked: Q64_03_64_138

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_03_64_138

Page: cote 64, scan 138. Written by tools/done.py from out/progress.log, 2026-12-02 13:06:23 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 2 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| low | 3 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 7 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:33:38 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=24
2026-12-02 12:34:52 UTC  CROP  P01 P01_c01.jpg scan_box=518,42,1225,125 size=700x82
2026-12-02 12:34:52 UTC  CROP  P06 P06_c01.jpg scan_box=253,783,398,939 size=651x700
2026-12-02 12:34:52 UTC  CROP  P07 P07_c01.jpg scan_box=398,762,770,865 size=700x194
2026-12-02 12:34:52 UTC  CROP  P07 P07_c02.jpg scan_box=1340,729,1537,877 size=700x526
2026-12-02 12:34:52 UTC  CROP  P08 P08_c01.jpg scan_box=454,841,683,942 size=700x309
2026-12-02 12:34:53 UTC  CROP  P09 P09_c01.jpg scan_box=462,945,913,1042 size=700x151
2026-12-02 12:34:53 UTC  CROP  P10 P10_c01.jpg scan_box=1212,937,1381,1019 size=700x340
2026-12-02 12:34:53 UTC  CROP  P13 P13_c01.jpg scan_box=272,1182,475,1254 size=700x248
2026-12-02 12:34:53 UTC  CROP  P19 P19_c01.jpg scan_box=227,1679,391,1738 size=700x252
2026-12-02 12:34:53 UTC  CROP  P20 P20_c01.jpg scan_box=574,1617,1043,1745 size=700x191
2026-12-02 12:34:53 UTC  CROP  P20 P20_c02.jpg scan_box=1033,1613,1517,1732 size=700x172
2026-12-02 12:34:54 UTC  CROP  P24 P24_c01.jpg scan_box=730,2173,1028,2271 size=700x230
2026-12-02 12:34:54 UTC  CROP  P25 P25_c01.jpg scan_box=15,861,283,1292 size=435x700 on=page.jpg
2026-12-02 12:34:54 UTC  CROP  X01 X01_c01.jpg scan_box=1095,153,1214,244 size=700x535 on=G01
2026-12-02 12:35:56 UTC  CROP  P11 P11_c01.jpg scan_box=261,1031,884,1175 size=700x162
2026-12-02 12:35:56 UTC  CROP  P14 P14_c01.jpg scan_box=540,1266,776,1344 size=700x231
2026-12-02 12:36:37 UTC  READINGS  places=14 letters=27 seen_sha256=3186d9d66210a3f9b9927deea1bf843a1bff0782f00648e43b59f09722fa5ef0
2026-12-02 12:39:54 UTC  APPLY  places=14 changed=7 page_sha256=9fe92d9b95d7df6d1f4867e042b3d2375513eebfb9817c8da93852edcf57a63d answers_sha256=cf933de136ce87ff70d927627dca0046298b825bfeabe39e24b7f8f085007371 unknown_commands=0
2026-12-02 12:39:54 UTC  DONE  all conditions hold
2026-12-02 13:02:01 UTC  APPLY  places=14 changed=7 page_sha256=9fe92d9b95d7df6d1f4867e042b3d2375513eebfb9817c8da93852edcf57a63d answers_sha256=502f403739c65b57918b4650171015b747ef465be78c8904c26dc1c223fe7d7b unknown_commands=0
2026-12-02 13:02:01 UTC  DONE  all conditions hold
2026-12-02 13:06:23 UTC  DONE  all conditions hold
```
