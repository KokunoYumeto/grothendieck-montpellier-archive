# How the run worked: Q100_02_100_003

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q100_02_100_003

Page: cote 100, scan 3. Written by tools/done.py from out/progress.log, 2026-12-02 12:51:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:11:35 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=14
2026-12-02 12:12:36 UTC  CROP  P01 P01_c01.jpg scan_box=217,140,369,232 size=700x424
2026-12-02 12:12:36 UTC  CROP  P02 P02_c01.jpg scan_box=838,193,994,263 size=700x314
2026-12-02 12:12:36 UTC  CROP  P06 P06_c01.jpg scan_box=220,377,464,450 size=700x209
2026-12-02 12:12:37 UTC  CROP  P10 P10_c01.jpg scan_box=1000,735,1200,823 size=700x308
2026-12-02 12:12:37 UTC  CROP  P11 P11_c01.jpg scan_box=871,777,1154,854 size=700x190
2026-12-02 12:12:37 UTC  CROP  P12 P12_c01.jpg scan_box=274,931,365,1017 size=700x662
2026-12-02 12:12:38 UTC  CROP  P13 P13_c01.jpg scan_box=1173,841,1635,958 size=700x177
2026-12-02 12:12:38 UTC  CROP  P13 P13_c02.jpg scan_box=298,1233,628,1345 size=700x238
2026-12-02 12:12:38 UTC  CROP  P14 P14_c01.jpg scan_box=1214,1345,1646,1447 size=700x165 on=G03
2026-12-02 12:12:38 UTC  CROP  P15 P15_c01.jpg scan_box=1226,1504,1640,1629 size=700x211
2026-12-02 12:12:38 UTC  CROP  P16 P16_c01.jpg scan_box=254,1690,672,1857 size=700x280
2026-12-02 12:13:36 UTC  CROP  P13 P13_c03.jpg scan_box=283,1420,697,1534 size=700x193
2026-12-02 12:14:42 UTC  READINGS  places=10 letters=19 seen_sha256=d1da6b837f709d4ccadd77afbb1fe475c0f383400009073a9332133250220b17
2026-12-02 12:16:23 UTC  CROP  P11 P11_c02.jpg scan_box=372,814,555,889 size=700x287
2026-12-02 12:16:23 UTC  CROP  X01 X01_c01.jpg scan_box=1116,205,1213,268 size=700x455 on=G01
2026-12-02 12:18:05 UTC  APPLY  places=10 changed=5 page_sha256=8374d872d84c8a355d79794053f3be77f6bbf3634c7f345a5bd2f68c6253e15a answers_sha256=263bf8637f26d09e253e657617679711ad7d27cf7ef36b653471f9f045f14317 unknown_commands=0
2026-12-02 12:18:06 UTC  DONE  all conditions hold
2026-12-02 12:49:57 UTC  APPLY  places=10 changed=6 page_sha256=3b9634d9d3de1fdbb0d67539019224f0d64eeb76299e5ea8bee7f3051eebfbea answers_sha256=9c202b9f4c67f78890b5a900ebfffab22e8e0e3b7a7f560e8e902f8fdacb24f7 unknown_commands=0
2026-12-02 12:49:58 UTC  DONE  all conditions hold
2026-12-02 12:51:00 UTC  DONE  all conditions hold
```
