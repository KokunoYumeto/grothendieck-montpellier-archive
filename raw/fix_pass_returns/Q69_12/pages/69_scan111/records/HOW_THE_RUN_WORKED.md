# How the run worked: Q69_12_69_111

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q69_12_69_111

Page: cote 69, scan 111. Written by tools/done.py from out/progress.log, 2026-12-02 13:07:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 1 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 5 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 2 |
| low | 3 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:37:44 UTC  PLACES  places=12 pictures=6 his=0 placed_by_map=13
2026-12-02 12:40:23 UTC  CROP  P01 P01_c01.jpg scan_box=884,2009,1204,2162 size=700x335 on=G06
2026-12-02 12:40:24 UTC  CROP  P01 P01_c02.jpg scan_box=35,2007,396,2193 size=700x361 on=page.jpg
2026-12-02 12:40:26 UTC  CROP  P02 P02_c01.jpg scan_box=545,1603,898,1773 size=700x337 on=G05
2026-12-02 12:40:28 UTC  CROP  P03 P03_c01.jpg scan_box=891,1452,1010,1546 size=700x553 on=G04
2026-12-02 12:40:29 UTC  CROP  P03 P03_c02.jpg scan_box=209,1452,461,1612 size=700x444 on=G04
2026-12-02 12:40:29 UTC  CROP  P04 P04_c01.jpg scan_box=349,1307,637,1441 size=700x326 on=G04
2026-12-02 12:40:30 UTC  CROP  P05 P05_c01.jpg scan_box=760,1224,1010,1282 size=700x162 on=G04
2026-12-02 12:40:31 UTC  CROP  P07 P07_c01.jpg scan_box=187,1012,612,1207 size=700x321 on=G03
2026-12-02 12:40:31 UTC  CROP  P08 P08_c01.jpg scan_box=700,897,1038,1183 size=700x592 on=G03
2026-12-02 12:40:32 UTC  CROP  P09 P09_c01.jpg scan_box=889,822,1074,888 size=700x250 on=G03
2026-12-02 12:40:33 UTC  CROP  P09 P09_c02.jpg scan_box=785,635,956,822 size=640x700 on=G03
2026-12-02 12:40:33 UTC  CROP  P10 P10_c01.jpg scan_box=477,739,698,874 size=700x428 on=G03
2026-12-02 12:40:34 UTC  CROP  P11 P11_c01.jpg scan_box=71,624,447,894 size=700x503 on=G03
2026-12-02 12:40:35 UTC  CROP  P12 P12_c01.jpg scan_box=205,460,565,600 size=700x272 on=G01
2026-12-02 12:40:35 UTC  CROP  P12 P12_c02.jpg scan_box=63,220,518,472 size=700x388 on=page.jpg
2026-12-02 12:40:36 UTC  CROP  P13 P13_c01.jpg scan_box=845,147,1091,231 size=700x239 on=G01
2026-12-02 12:40:37 UTC  CROP  P13 P13_c02.jpg scan_box=587,138,820,257 size=700x358 on=G01
2026-12-02 12:42:03 UTC  READINGS  places=12 letters=24 seen_sha256=28568a998228223358f737dd71bb0305d02805be1a28c9e6e62a929ef3d2dd12
2026-12-02 12:43:14 UTC  CROP-REFUSED  P09 used=17 cap=17
2026-12-02 12:46:54 UTC  APPLY  places=12 changed=11 page_sha256=763aa157535a58d966d02c2a791107c8a5e266fd140ba125531221d8a4aad15b answers_sha256=15fe6f4abf0ee0e07f6e5d76d2f15b379dc2f4c3d774fd817de071411095358b unknown_commands=0
2026-12-02 12:46:55 UTC  DONE  all conditions hold
2026-12-02 13:07:05 UTC  DONE  all conditions hold
```
