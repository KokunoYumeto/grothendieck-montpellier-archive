# How the run worked: Q12s_01_12_016

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q12s_01_12_016

Page: cote 12, scan 16. Written by tools/done.py from out/progress.log, 2026-12-02 16:00:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 6 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 4 |
| SKELETON | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 6 |
| low | 4 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 7 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:56:38 UTC  PLACES  places=15 pictures=6 his=0 placed_by_map=20
2026-12-02 15:57:30 UTC  CROP  P02 P02_c01.jpg scan_box=1460,19,1675,183 size=700x534 on=page.jpg
2026-12-02 15:57:30 UTC  CROP  P03 P03_c01.jpg scan_box=523,146,868,233 size=700x177
2026-12-02 15:57:30 UTC  CROP  P05 P05_c01.jpg scan_box=640,225,812,325 size=700x407
2026-12-02 15:57:30 UTC  CROP  P06 P06_c01.jpg scan_box=1026,243,1129,311 size=700x462
2026-12-02 15:57:30 UTC  CROP  P08 P08_c01.jpg scan_box=1579,238,1674,349 size=599x700 on=G01
2026-12-02 15:57:30 UTC  CROP  P10 P10_c01.jpg scan_box=1339,354,1432,424 size=700x527
2026-12-02 15:57:31 UTC  CROP  P13 P13_c01.jpg scan_box=710,550,1169,634 size=700x128
2026-12-02 15:57:31 UTC  CROP  P13 P13_c02.jpg scan_box=488,1104,683,1212 size=700x388 on=page.jpg
2026-12-02 15:57:31 UTC  CROP  P14 P14_c01.jpg scan_box=705,715,864,810 size=700x418
2026-12-02 15:57:31 UTC  CROP  P14 P14_c02.jpg scan_box=908,711,1096,807 size=700x357
2026-12-02 15:57:31 UTC  CROP  P15 P15_c01.jpg scan_box=279,920,520,1001 size=700x235
2026-12-02 15:57:31 UTC  CROP  P16 P16_c01.jpg scan_box=1082,1228,1189,1304 size=700x497
2026-12-02 15:57:32 UTC  CROP  P18 P18_c01.jpg scan_box=961,1563,1106,1650 size=700x420
2026-12-02 15:57:32 UTC  CROP  P19 P19_c01.jpg scan_box=688,1678,885,1759 size=700x288
2026-12-02 15:57:32 UTC  CROP  P19 P19_c02.jpg scan_box=948,1671,1055,1751 size=700x523
2026-12-02 15:58:44 UTC  READINGS  places=15 letters=18 seen_sha256=d86e00c0238b2d78bf3371e09911b671480da62b2eadb3b44efa6086f9f2c837
2026-12-02 16:00:35 UTC  APPLY  places=15 changed=6 page_sha256=3301ecba0ffdac07b7c5a020bc3e2c776e37494d7255f9d2888ba5892eb20af4 answers_sha256=cf7ce74059f675500b25ee8e4efea2358b6aa9ef5ba6c0d70b434147c65357bb unknown_commands=0
2026-12-02 16:00:36 UTC  DONE  all conditions hold
```
