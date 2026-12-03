# How the run worked: Q156x9_13_156-9_063

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_13_156-9_063

Page: cote 156-9, scan 63. Written by tools/done.py from out/progress.log, 2026-12-03 15:09:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 6 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SENSE | 3 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 9 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 3 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:44:45 UTC  PLACES  places=15 pictures=5 his=0 placed_by_map=16
2026-12-03 14:45:58 UTC  CROP  P02 P02_c01.jpg scan_box=558,613,907,704 size=700x183
2026-12-03 14:45:58 UTC  CROP  P02 P02_c02.jpg scan_box=992,587,1366,689 size=700x191
2026-12-03 14:45:59 UTC  CROP  P03 P03_c01.jpg scan_box=782,722,1149,825 size=700x196
2026-12-03 14:45:59 UTC  CROP  P03 P03_c02.jpg scan_box=1405,711,1594,820 size=700x404
2026-12-03 14:45:59 UTC  CROP  P04 P04_c01.jpg scan_box=266,785,412,955 size=601x700
2026-12-03 14:45:59 UTC  CROP  P04 P04_c02.jpg scan_box=891,848,1094,934 size=700x297
2026-12-03 14:45:59 UTC  CROP  P05 P05_c01.jpg scan_box=1133,942,1528,1045 size=700x183
2026-12-03 14:46:00 UTC  CROP  P06 P06_c01.jpg scan_box=598,1136,959,1233 size=700x188
2026-12-03 14:46:00 UTC  CROP  P08 P08_c01.jpg scan_box=546,1333,818,1420 size=700x224
2026-12-03 14:46:00 UTC  CROP  P09 P09_c01.jpg scan_box=292,1605,1452,1800 size=700x118
2026-12-03 14:46:00 UTC  CROP  P10 P10_c01.jpg scan_box=824,1698,933,1791 size=700x597
2026-12-03 14:46:00 UTC  CROP  P11 P11_c01.jpg scan_box=881,1859,987,1945 size=700x568
2026-12-03 14:46:01 UTC  CROP  P11 P11_c02.jpg scan_box=1278,1845,1527,1951 size=700x298
2026-12-03 14:46:01 UTC  CROP  P12 P12_c01.jpg scan_box=311,1996,483,2045 size=700x199
2026-12-03 14:46:01 UTC  CROP  P13 P13_c01.jpg scan_box=551,2019,740,2092 size=700x270
2026-12-03 14:46:01 UTC  CROP  P14 P14_c01.jpg scan_box=546,2066,882,2140 size=700x154
2026-12-03 14:46:01 UTC  CROP  P15 P15_c01.jpg scan_box=790,2050,1214,2144 size=700x155
2026-12-03 14:46:02 UTC  CROP  P15 P15_c02.jpg scan_box=1236,2008,1666,2122 size=700x186
2026-12-03 14:46:02 UTC  CROP  P16 P16_c01.jpg scan_box=485,2167,850,2252 size=700x163
2026-12-03 14:46:02 UTC  CROP  P16 P16_c02.jpg scan_box=1171,2240,1666,2344 size=700x147
2026-12-03 14:46:34 UTC  CROP  P16 P16_c03.jpg scan_box=742,2164,816,2252 size=589x700
2026-12-03 14:47:03 UTC  READINGS  places=15 letters=30 seen_sha256=8f7bc40aa6ceaaa51f12fc78c23f52d51290ba3e7bfba2425144cfdd0a6da4e2
2026-12-03 14:49:13 UTC  APPLY  places=15 changed=10 page_sha256=58f4e26ae3184b2476c39a1e048fc3e133896b8902a282f9b45eb6a50392ae82 answers_sha256=efe9a07161e5c2a2097ea9cb12807ccb644cc607e9272f0da2318101be8aa933 unknown_commands=0
2026-12-03 14:49:13 UTC  DONE  all conditions hold
2026-12-03 15:05:06 UTC  APPLY  places=15 changed=11 page_sha256=15df13a65de94d0c1719c980f4918d7d96b1f1ec212b14ec1d60359766be6699 answers_sha256=b1fce3f4c7fbab45c9099a1ac44bdbc2eb87cf9c68f565ddd3b777770774cfef unknown_commands=0
2026-12-03 15:05:06 UTC  DONE  all conditions hold
2026-12-03 15:09:17 UTC  DONE  all conditions hold
```
