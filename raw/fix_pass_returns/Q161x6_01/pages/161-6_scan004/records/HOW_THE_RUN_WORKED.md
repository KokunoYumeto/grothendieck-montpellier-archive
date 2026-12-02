# How the run worked: Q161x6_01_161-6_004

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x6_01_161-6_004

Page: cote 161-6, scan 4. Written by tools/done.py from out/progress.log, 2026-12-02 09:48:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 11 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 10 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:06:42 UTC  PLACES  places=16 pictures=6 his=0 placed_by_map=26
2026-12-02 09:07:54 UTC  CROP  P01 P01_c01.jpg scan_box=144,181,393,247 size=700x186
2026-12-02 09:07:54 UTC  CROP  P02 P02_c01.jpg scan_box=805,178,1279,257 size=700x117
2026-12-02 09:07:54 UTC  CROP  P02 P02_c02.jpg scan_box=1204,168,1681,257 size=700x131
2026-12-02 09:07:55 UTC  CROP  P08 P08_c01.jpg scan_box=1116,581,1290,637 size=700x225
2026-12-02 09:07:55 UTC  CROP  P09 P09_c01.jpg scan_box=1379,550,1551,638 size=700x358
2026-12-02 09:07:55 UTC  CROP  P11 P11_c01.jpg scan_box=956,794,1087,856 size=700x331
2026-12-02 09:07:55 UTC  CROP  P14 P14_c01.jpg scan_box=931,972,1109,1022 size=700x197
2026-12-02 09:07:55 UTC  CROP  P14 P14_c02.jpg scan_box=1361,964,1711,1018 size=700x108
2026-12-02 09:07:55 UTC  CROP  P16 P16_c01.jpg scan_box=731,1263,1132,1341 size=700x136
2026-12-02 09:07:56 UTC  CROP  P18 P18_c01.jpg scan_box=221,1397,413,1477 size=700x292
2026-12-02 09:07:56 UTC  CROP  P21 P21_c01.jpg scan_box=642,1618,813,1669 size=700x209
2026-12-02 09:07:56 UTC  CROP  P22 P22_c01.jpg scan_box=277,1689,360,1752 size=700x531
2026-12-02 09:07:56 UTC  CROP  P24 P24_c01.jpg scan_box=624,1752,1027,1810 size=700x101
2026-12-02 09:07:56 UTC  CROP  P26 P26_c01.jpg scan_box=86,1982,189,2032 size=700x340
2026-12-02 09:07:56 UTC  CROP  P27 P27_c01.jpg scan_box=63,1911,182,1957 size=700x271
2026-12-02 09:07:56 UTC  CROP  P28 P28_c01.jpg scan_box=622,1960,900,2021 size=700x154
2026-12-02 09:07:57 UTC  CROP  P28 P28_c02.jpg scan_box=1356,2026,1707,2107 size=700x162
2026-12-02 09:09:11 UTC  READINGS  places=16 letters=31 seen_sha256=34d650ce89e2200c499e940bca972bbc879cdbdcb95d6e0665be246e8a5d9644
2026-12-02 09:10:29 UTC  CROP  P09 P09_c02.jpg scan_box=1484,586,1722,653 size=700x197
2026-12-02 09:10:29 UTC  CROP  P07 P07_c01.jpg scan_box=296,512,564,587 size=700x196
2026-12-02 09:10:29 UTC  CROP  P15 P15_c01.jpg scan_box=580,1206,761,1269 size=700x244
2026-12-02 09:11:54 UTC  APPLY  places=16 changed=4 page_sha256=d55cc17082c2ce0630884784fea16e73939405f75476bc26279d80710c59ff20 answers_sha256=4d8ecc8470461a96a2162e4436c15f5e497beebcfb476ed0e6dc53c0f2333f44 unknown_commands=0
2026-12-02 09:11:54 UTC  DONE  all conditions hold
2026-12-02 09:46:42 UTC  APPLY  places=16 changed=4 page_sha256=d55cc17082c2ce0630884784fea16e73939405f75476bc26279d80710c59ff20 answers_sha256=8dc52395d7f5f3519511e05dcdaadf2d27f688d966c3d6b6b97ec0e7f29f2725 unknown_commands=0
2026-12-02 09:46:42 UTC  DONE  all conditions hold
2026-12-02 09:48:00 UTC  DONE  all conditions hold
```
