# How the run worked: Q33_08_33_110

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q33_08_33_110

Page: cote 33, scan 110. Written by tools/done.py from out/progress.log, 2026-12-02 12:13:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 4 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 4 |
| SKELETON | 5 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 12 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:59:33 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=18
2026-12-02 12:00:47 UTC  CROP  P02 P02_c01.jpg scan_box=361,278,501,350 size=700x360
2026-12-02 12:00:47 UTC  CROP  P04 P04_c01.jpg scan_box=700,225,1107,321 size=700x165
2026-12-02 12:00:47 UTC  CROP  P04 P04_c02.jpg scan_box=1122,202,1689,291 size=700x110
2026-12-02 12:00:47 UTC  CROP  P07 P07_c01.jpg scan_box=363,538,526,658 size=700x515
2026-12-02 12:00:48 UTC  CROP  P08 P08_c01.jpg scan_box=598,591,759,663 size=700x313
2026-12-02 12:00:48 UTC  CROP  P09 P09_c01.jpg scan_box=942,671,1179,741 size=700x207
2026-12-02 12:00:48 UTC  CROP  P10 P10_c01.jpg scan_box=560,785,680,850 size=700x379
2026-12-02 12:00:48 UTC  CROP  P11 P11_c01.jpg scan_box=966,772,1082,838 size=700x398
2026-12-02 12:00:48 UTC  CROP  P12 P12_c01.jpg scan_box=250,883,466,986 size=700x334
2026-12-02 12:00:48 UTC  CROP  P14 P14_c01.jpg scan_box=714,1339,1116,1571 size=700x404
2026-12-02 12:00:49 UTC  CROP  P14 P14_c02.jpg scan_box=1266,1246,1706,1532 size=700x455
2026-12-02 12:00:49 UTC  CROP  P15 P15_c01.jpg scan_box=472,1580,795,1676 size=700x208
2026-12-02 12:00:49 UTC  CROP  P16 P16_c01.jpg scan_box=823,1576,1000,1663 size=700x344
2026-12-02 12:00:49 UTC  CROP  P17 P17_c01.jpg scan_box=772,1790,1164,1871 size=700x145
2026-12-02 12:00:49 UTC  CROP  P17 P17_c02.jpg scan_box=1303,1710,1686,1982 size=700x497
2026-12-02 12:00:49 UTC  CROP  P18 P18_c01.jpg scan_box=789,2017,961,2151 size=700x545
2026-12-02 12:00:50 UTC  CROP  P18 P18_c02.jpg scan_box=1284,2163,1554,2215 size=700x135
2026-12-02 12:01:48 UTC  READINGS  places=13 letters=26 seen_sha256=64afb03e442a3ca9ae51a87239bb0bd301fe5dc598c407a70316fde733f1cfad
2026-12-02 12:02:57 UTC  CROP  P11 P11_c02.jpg scan_box=722,778,973,880 size=700x284
2026-12-02 12:04:07 UTC  APPLY  places=13 changed=5 page_sha256=96d75d92916a43200ea24a42ef557d7948d1aa81f1687c32f4429b6514798680 answers_sha256=e3d8f1d1d629b77469fcb32ed43b478065a5c169716e314b97d8f5d1b9d38844 unknown_commands=0
2026-12-02 12:04:08 UTC  DONE  all conditions hold
2026-12-02 12:13:48 UTC  DONE  all conditions hold
```
