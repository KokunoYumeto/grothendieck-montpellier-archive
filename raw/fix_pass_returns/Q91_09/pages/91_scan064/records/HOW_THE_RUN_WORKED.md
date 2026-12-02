# How the run worked: Q91_09_91_064

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q91_09_91_064

Page: cote 91, scan 64. Written by tools/done.py from out/progress.log, 2026-12-02 13:12:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SKELETON | 5 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:45:49 UTC  PLACES  places=10 pictures=3 his=0 placed_by_map=17
2026-12-02 12:46:21 UTC  CROP  P03 P03_c01.jpg scan_box=754,280,832,338 size=700x521
2026-12-02 12:46:21 UTC  CROP  P06 P06_c01.jpg scan_box=518,668,738,750 size=700x261
2026-12-02 12:46:21 UTC  CROP  P07 P07_c01.jpg scan_box=1349,659,1502,746 size=700x398
2026-12-02 12:46:22 UTC  CROP  P08 P08_c01.jpg scan_box=422,1013,555,1074 size=700x321
2026-12-02 12:46:22 UTC  CROP  P09 P09_c01.jpg scan_box=712,1113,1122,1208 size=700x162
2026-12-02 12:46:22 UTC  CROP  P10 P10_c01.jpg scan_box=1393,1126,1641,1206 size=700x226
2026-12-02 12:46:22 UTC  CROP  P12 P12_c01.jpg scan_box=481,1434,750,1513 size=700x206
2026-12-02 12:46:23 UTC  CROP  P14 P14_c01.jpg scan_box=959,1663,1086,1728 size=700x358
2026-12-02 12:46:23 UTC  CROP  P16 P16_c01.jpg scan_box=685,2106,990,2155 size=700x112
2026-12-02 12:46:23 UTC  CROP  P17 P17_c01.jpg scan_box=475,2166,550,2207 size=700x383
2026-12-02 12:46:51 UTC  READINGS  places=10 letters=18 seen_sha256=0c68f5c03fb0c91213e506776188a63e7512f20833bbc9699c35893429c23c95
2026-12-02 12:47:59 UTC  CROP  P17 P17_c02.jpg scan_box=1215,2087,1706,2158 size=700x101
2026-12-02 12:47:59 UTC  CROP  X01 X01_c01.jpg scan_box=483,140,644,227 size=700x378 on=G01
2026-12-02 12:49:28 UTC  APPLY  places=10 changed=5 page_sha256=130f47b98123a264ea5f8156e42d5b78049e7043e3747f5d7031e509f6a1af10 answers_sha256=4935a6e6f8b7dc017d6d6b512b8779748a7cd0dcad8ce9c6ea8c37a30e7e0eff unknown_commands=0
2026-12-02 12:49:28 UTC  DONE  all conditions hold
2026-12-02 12:57:45 UTC  APPLY  places=10 changed=5 page_sha256=4d4dce58099dc08775c592ecc777ef21994f6f473825fe7a75f9024acedff852 answers_sha256=4518f88f1c5e826c6d0a11168432df532eee1127a64e2fc51c9bc5cadfa97da3 unknown_commands=0
2026-12-02 12:57:45 UTC  DONE  all conditions hold
2026-12-02 13:12:55 UTC  DONE  all conditions hold
```
