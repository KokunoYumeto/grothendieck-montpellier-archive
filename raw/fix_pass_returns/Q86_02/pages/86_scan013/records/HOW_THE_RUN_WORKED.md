# How the run worked: Q86_02_86_013

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q86_02_86_013

Page: cote 86, scan 13. Written by tools/done.py from out/progress.log, 2026-12-02 09:44:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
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
| INK | 3 |
| PAGE | 4 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 7 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:35:35 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=15
2026-12-02 09:37:32 UTC  CROP  P01 P01_c01.jpg scan_box=1128,188,1237,288 size=700x642
2026-12-02 09:37:32 UTC  CROP  P01 P01_c02.jpg scan_box=1418,211,1662,295 size=700x241
2026-12-02 09:37:32 UTC  CROP  P02 P02_c01.jpg scan_box=871,349,1094,520 size=700x537
2026-12-02 09:37:32 UTC  CROP  P03 P03_c01.jpg scan_box=1403,555,1671,653 size=700x256
2026-12-02 09:37:32 UTC  CROP  P05 P05_c01.jpg scan_box=271,803,415,888 size=700x413
2026-12-02 09:37:33 UTC  CROP  P06 P06_c01.jpg scan_box=744,797,856,893 size=700x600
2026-12-02 09:37:33 UTC  CROP  P07 P07_c01.jpg scan_box=453,961,720,1053 size=700x241
2026-12-02 09:37:33 UTC  CROP  P07 P07_c02.jpg scan_box=896,1065,1085,1152 size=700x322
2026-12-02 09:37:33 UTC  CROP  P07 P07_c03.jpg scan_box=460,1189,1084,1294 size=700x118
2026-12-02 09:37:33 UTC  CROP  P10 P10_c01.jpg scan_box=1446,1499,1552,1585 size=700x568
2026-12-02 09:37:34 UTC  CROP  P12 P12_c01.jpg scan_box=264,1747,461,1858 size=700x394
2026-12-02 09:37:34 UTC  CROP  P14 P14_c01.jpg scan_box=759,2038,1382,2120 size=700x92
2026-12-02 09:37:34 UTC  CROP  P15 P15_c01.jpg scan_box=939,2123,1113,2187 size=700x257
2026-12-02 09:38:26 UTC  READINGS  places=10 letters=20 seen_sha256=92af9655725de0581aab36b2c67612ebc181b11580fd71b1c61f40678294b846
2026-12-02 09:39:54 UTC  CROP  X01 X01_c01.jpg scan_box=1350,2068,1671,2325 size=700x560 on=page.jpg
2026-12-02 09:41:45 UTC  APPLY  places=10 changed=5 page_sha256=f3e3eeb24dddb2fc3f4f1c1f78cca0c2e637a90c3dbaefc1a30d4b30b461aa01 answers_sha256=74f911b0d13191273a412959eee1861880d9a4cc23bb126a172175c932f5a4d9 unknown_commands=0
2026-12-02 09:41:45 UTC  DONE  all conditions hold
2026-12-02 09:43:17 UTC  APPLY  places=10 changed=5 page_sha256=f3e3eeb24dddb2fc3f4f1c1f78cca0c2e637a90c3dbaefc1a30d4b30b461aa01 answers_sha256=b261dca66210ceeb34366639a5c1d97cbe8ad89f88fe042a334308260da9c393 unknown_commands=0
2026-12-02 09:43:17 UTC  DONE  all conditions hold
2026-12-02 09:44:58 UTC  DONE  all conditions hold
```
