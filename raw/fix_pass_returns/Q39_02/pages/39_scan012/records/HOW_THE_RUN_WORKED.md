# How the run worked: Q39_02_39_012

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q39_02_39_012

Page: cote 39, scan 12. Written by tools/done.py from out/progress.log, 2026-12-02 10:07:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 7 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 11 |
| low | 3 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:04:48 UTC  PLACES  places=21 pictures=9 his=0 placed_by_map=42
2026-12-02 09:13:02 UTC  CROP  P01 P01_c01.jpg scan_box=235,137,562,225 size=700x188
2026-12-02 09:13:02 UTC  CROP  P02 P02_c01.jpg scan_box=301,250,378,313 size=700x573
2026-12-02 09:13:02 UTC  CROP  P03 P03_c01.jpg scan_box=1305,228,1558,302 size=700x205
2026-12-02 09:13:03 UTC  CROP  P07 P07_c01.jpg scan_box=242,518,559,657 size=700x307
2026-12-02 09:13:03 UTC  CROP  P07 P07_c02.jpg scan_box=952,503,1337,661 size=700x287
2026-12-02 09:13:03 UTC  CROP  P11 P11_c01.jpg scan_box=268,803,368,875 size=700x504
2026-12-02 09:13:03 UTC  CROP  P16 P16_c01.jpg scan_box=464,1001,979,1104 size=700x140
2026-12-02 09:13:03 UTC  CROP  P22 P22_c01.jpg scan_box=1444,1193,1613,1271 size=700x323
2026-12-02 09:13:03 UTC  CROP  P24 P24_c01.jpg scan_box=855,1273,1493,1357 size=700x92
2026-12-02 09:13:04 UTC  CROP  P25 P25_c01.jpg scan_box=875,1366,1225,1457 size=700x182
2026-12-02 09:13:04 UTC  CROP  P29 P29_c01.jpg scan_box=1550,1623,1661,1700 size=700x486
2026-12-02 09:13:04 UTC  CROP  P30 P30_c01.jpg scan_box=545,1714,697,1792 size=700x359
2026-12-02 09:13:04 UTC  CROP  P31 P31_c01.jpg scan_box=825,1715,925,1787 size=700x504
2026-12-02 09:13:04 UTC  CROP  P32 P32_c01.jpg scan_box=636,1807,709,1869 size=700x595
2026-12-02 09:13:04 UTC  CROP  P35 P35_c01.jpg scan_box=1036,1871,1654,1958 size=700x99
2026-12-02 09:13:05 UTC  CROP  P39 P39_c01.jpg scan_box=691,2024,855,2091 size=700x286
2026-12-02 09:13:05 UTC  CROP  P40 P40_c01.jpg scan_box=746,2060,1043,2140 size=700x189
2026-12-02 09:13:05 UTC  CROP  P40 P40_c02.jpg scan_box=1204,2057,1593,2143 size=700x155
2026-12-02 09:13:05 UTC  CROP  P42 P42_c01.jpg scan_box=195,2228,645,2332 size=700x162
2026-12-02 09:13:05 UTC  CROP  P42 P42_c02.jpg scan_box=1008,2228,1665,2327 size=700x105
2026-12-02 09:13:05 UTC  CROP  P43 P43_c01.jpg scan_box=21,204,344,411 size=700x449
2026-12-02 09:13:05 UTC  CROP  P44 P44_c01.jpg scan_box=48,1023,283,1260 size=694x700
2026-12-02 09:13:06 UTC  CROP  P45 P45_c01.jpg scan_box=19,1782,300,1932 size=700x374
2026-12-02 09:13:06 UTC  CROP  P46 P46_c01.jpg scan_box=13,1938,403,2327 size=700x698
2026-12-02 09:14:29 UTC  READINGS  places=21 letters=42 seen_sha256=c4304af1ad58af03585cb3c3b954c664ad931ec13fcf4899e7ac57f1e5cae1ce
2026-12-02 09:26:55 UTC  CROP  P07 P07_c03.jpg scan_box=603,517,928,648 size=700x282
2026-12-02 09:30:32 UTC  CROP  P36 P36_c01.jpg scan_box=547,1966,1091,2058 size=700x118 on=G05
2026-12-02 09:39:17 UTC  APPLY  places=21 changed=17 page_sha256=025782dfe5aa2b89da8366807b5403f5d061840b9f98b2f33f2162ccf10055bb answers_sha256=2ae4f92f2b6a29860d472bf6800f526ca7bdb474b5dd4ac73ed2191eaaead389 unknown_commands=0
2026-12-02 09:39:17 UTC  DONE  all conditions hold
2026-12-02 10:07:26 UTC  DONE  all conditions hold
```
