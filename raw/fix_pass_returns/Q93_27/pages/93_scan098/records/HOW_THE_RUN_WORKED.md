# How the run worked: Q93_27_93_098

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_27_93_098

Page: cote 93, scan 98. Written by tools/done.py from out/progress.log, 2026-12-02 09:06:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 4 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 6 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 16 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| changed, without a close-up | 1 |
| kept, on a close-up | 12 |

Changed without a close-up: X02 (none (G05 x1.00)).

## The log

```
2026-12-02 08:54:05 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=21
2026-12-02 08:55:49 UTC  CROP  P01 P01_c01.jpg scan_box=528,49,750,115 size=700x208
2026-12-02 08:55:49 UTC  CROP  P02 P02_c01.jpg scan_box=855,45,1013,111 size=700x292
2026-12-02 08:55:49 UTC  CROP  P04 P04_c01.jpg scan_box=832,220,924,295 size=700x571
2026-12-02 08:55:49 UTC  CROP  P05 P05_c01.jpg scan_box=1021,213,1267,294 size=700x230
2026-12-02 08:55:49 UTC  CROP  P05 P05_c02.jpg scan_box=1267,202,1470,315 size=700x390
2026-12-02 08:55:49 UTC  CROP  P06 P06_c01.jpg scan_box=575,322,899,400 size=700x169
2026-12-02 08:55:50 UTC  CROP  P06 P06_c02.jpg scan_box=1104,303,1462,399 size=700x188
2026-12-02 08:55:50 UTC  CROP  P07 P07_c01.jpg scan_box=402,423,530,484 size=700x334
2026-12-02 08:55:50 UTC  CROP  P08 P08_c01.jpg scan_box=949,449,1224,562 size=700x288
2026-12-02 08:55:50 UTC  CROP  P10 P10_c01.jpg scan_box=503,642,600,705 size=700x455
2026-12-02 08:55:50 UTC  CROP  P11 P11_c01.jpg scan_box=263,825,349,893 size=700x553
2026-12-02 08:55:50 UTC  CROP  P12 P12_c01.jpg scan_box=508,980,637,1050 size=700x380
2026-12-02 08:55:51 UTC  CROP  P13 P13_c01.jpg scan_box=446,1051,524,1121 size=700x628
2026-12-02 08:55:51 UTC  CROP  P14 P14_c01.jpg scan_box=272,1160,458,1236 size=700x286
2026-12-02 08:55:51 UTC  CROP  P15 P15_c01.jpg scan_box=610,1277,1082,1363 size=700x128
2026-12-02 08:55:51 UTC  CROP  P16 P16_c01.jpg scan_box=667,1379,851,1468 size=700x339
2026-12-02 08:55:51 UTC  CROP  P18 P18_c01.jpg scan_box=762,1623,881,1706 size=700x488
2026-12-02 08:55:51 UTC  CROP  P19 P19_c01.jpg scan_box=730,2002,990,2105 size=700x277
2026-12-02 08:55:51 UTC  CROP  P20 P20_c01.jpg scan_box=302,2098,660,2178 size=700x156
2026-12-02 08:55:52 UTC  CROP  P21 P21_c01.jpg scan_box=658,2141,1157,2205 size=700x90
2026-12-02 08:56:45 UTC  READINGS  places=18 letters=35 seen_sha256=41c96b256533e4674bd5699c6a3521c01d372354a215457718831edf438773e6
2026-12-02 08:57:45 UTC  CROP  X01 X01_c01.jpg scan_box=888,222,1001,289 size=700x415 on=G01
2026-12-02 08:57:45 UTC  CROP  P07 P07_c02.jpg scan_box=566,397,772,477 size=700x272
2026-12-02 08:59:47 UTC  APPLY  places=18 changed=8 page_sha256=168c578bcd2b364e0507f075c9aa397383677b564cba3db7f347127bc2b4f7d3 answers_sha256=2f0fc6ef27258e2fb340867f9d514ee5abbd9c74d32bdef1b61ee8bbc1bdeda3 unknown_commands=0
2026-12-02 08:59:47 UTC  DONE  all conditions hold
2026-12-02 09:03:57 UTC  APPLY  places=18 changed=8 page_sha256=e2df8d1c2e45f934f3e1961bf265034c921872a4eeb10fd601f4448428191d58 answers_sha256=022061d386f8160646b5bb1fa5e083f18e4b97995714823c2b46d8922bc99ae0 unknown_commands=0
2026-12-02 09:03:58 UTC  DONE  all conditions hold
2026-12-02 09:06:48 UTC  DONE  all conditions hold
```
