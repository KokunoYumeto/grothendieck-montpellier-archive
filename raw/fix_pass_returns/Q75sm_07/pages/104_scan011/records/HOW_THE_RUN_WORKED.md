# How the run worked: Q75sm_07_104_011

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q75sm_07_104_011

Page: cote 104, scan 11. Written by tools/done.py from out/progress.log, 2026-12-02 16:27:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 2 |
| low | 2 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| changed, without a close-up | 1 |
| kept, on a close-up | 7 |

Changed without a close-up: P05 (none (G02 x0.80)).

## The log

```
2026-12-02 16:01:28 UTC  PLACES  places=11 pictures=7 his=0 placed_by_map=26
2026-12-02 16:03:22 UTC  CROP  P06 P06_c01.jpg scan_box=1005,761,1513,888 size=700x175
2026-12-02 16:03:22 UTC  CROP  P08 P08_c01.jpg scan_box=947,849,1514,1023 size=700x215
2026-12-02 16:03:22 UTC  CROP  P11 P11_c01.jpg scan_box=266,1152,708,1279 size=700x201
2026-12-02 16:03:22 UTC  CROP  P12 P12_c01.jpg scan_box=1089,1373,1174,1486 size=527x700 on=G03
2026-12-02 16:03:22 UTC  CROP  P14 P14_c01.jpg scan_box=918,1506,1341,1635 size=700x213
2026-12-02 16:03:22 UTC  CROP  P22 P22_c01.jpg scan_box=856,2081,1077,2194 size=700x358
2026-12-02 16:03:22 UTC  CROP  P24 P24_c01.jpg scan_box=1411,2107,1668,2199 size=700x251
2026-12-02 16:03:23 UTC  CROP  P25 P25_c01.jpg scan_box=271,2191,921,2276 size=700x92
2026-12-02 16:03:23 UTC  CROP  P27 P27_c01.jpg scan_box=21,546,274,728 size=700x504 on=G02
2026-12-02 16:03:23 UTC  CROP  P27 P27_c02.jpg scan_box=21,613,278,848 size=700x640 on=G02
2026-12-02 16:03:23 UTC  CROP  P28 P28_c01.jpg scan_box=103,1063,359,1367 size=589x700
2026-12-02 16:03:23 UTC  CROP  P28 P28_c02.jpg scan_box=54,1414,312,1675 size=692x700 on=G04
2026-12-02 16:03:23 UTC  CROP  P29 P29_c01.jpg scan_box=21,1716,277,1977 size=687x700 on=G04
2026-12-02 16:04:50 UTC  READINGS  places=11 letters=11 seen_sha256=2a35258f2c30e9d2b4b8f54eac829a1404baa7fdbce40b905bcf17771375e9f2
2026-12-02 16:26:33 UTC  APPLY  places=11 changed=4 page_sha256=546c3b97e95c86945e2bc5abd05d7fa9984833f5762feb10d377d340a14a318d answers_sha256=7ceedd568bf6c6e45426ba7aec632ee1c0bf1d2b9b089459a7b744c9e9a27669 unknown_commands=1
2026-12-02 16:26:33 UTC  DONE  all conditions hold
2026-12-02 16:26:47 UTC  APPLY  places=11 changed=4 page_sha256=646f924a82cc7c7edaec71991ea98638cdbf135b75fe22d9d87e15cb3a124bcd answers_sha256=c795af71383178fe89c4a7568cc92594c8911d49fa81626fcf6096a78321871e unknown_commands=0
2026-12-02 16:26:47 UTC  DONE  all conditions hold
2026-12-02 16:27:52 UTC  DONE  all conditions hold
```
