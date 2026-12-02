# How the run worked: Q73_04_73_022

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q73_04_73_022

Page: cote 73, scan 22. Written by tools/done.py from out/progress.log, 2026-12-02 09:34:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 3 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| PLAIN | 1 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 5 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:05:19 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=13
2026-12-02 09:06:39 UTC  CROP  P02 P02_c01.jpg scan_box=356,24,528,143 size=700x484
2026-12-02 09:06:39 UTC  CROP  P02 P02_c02.jpg scan_box=684,18,863,61 size=700x168
2026-12-02 09:06:39 UTC  CROP  P03 P03_c01.jpg scan_box=299,203,758,261 size=700x88
2026-12-02 09:06:40 UTC  CROP  P03 P03_c02.jpg scan_box=519,371,738,495 size=700x396
2026-12-02 09:06:40 UTC  CROP  P04 P04_c01.jpg scan_box=1278,483,1668,608 size=700x224
2026-12-02 09:06:40 UTC  CROP  P05 P05_c01.jpg scan_box=364,665,677,747 size=700x183
2026-12-02 09:06:40 UTC  CROP  P06 P06_c01.jpg scan_box=810,707,1312,814 size=700x149
2026-12-02 09:06:40 UTC  CROP  P06 P06_c02.jpg scan_box=1183,791,1375,892 size=700x368
2026-12-02 09:06:40 UTC  CROP  P07 P07_c01.jpg scan_box=766,1064,1003,1277 size=700x629
2026-12-02 09:06:41 UTC  CROP  P07 P07_c02.jpg scan_box=1150,1059,1665,1253 size=700x264
2026-12-02 09:06:41 UTC  CROP  P08 P08_c01.jpg scan_box=395,1315,939,1550 size=700x302
2026-12-02 09:06:41 UTC  CROP  P10 P10_c01.jpg scan_box=956,1684,1223,1811 size=700x333
2026-12-02 09:06:41 UTC  CROP  P10 P10_c02.jpg scan_box=1335,1869,1603,1964 size=700x248
2026-12-02 09:06:41 UTC  CROP  P11 P11_c01.jpg scan_box=392,1959,514,2023 size=700x367
2026-12-02 09:06:41 UTC  CROP  P13 P13_c01.jpg scan_box=216,2088,356,2218 size=700x650
2026-12-02 09:06:42 UTC  CROP  P14 P14_c01.jpg scan_box=1553,0,1677,171 size=508x700 on=page.jpg
2026-12-02 09:07:45 UTC  READINGS  places=12 letters=24 seen_sha256=2b3f33410c9dcd4490b83453688afc8fae71cecdf3e60ff5f5454b4657e9371d
2026-12-02 09:08:36 UTC  CROP  P08 P08_c02.jpg scan_box=1465,1379,1677,1567 size=700x621 on=page.jpg
2026-12-02 09:08:36 UTC  CROP  P10 P10_c03.jpg scan_box=379,1734,631,1809 size=700x208
2026-12-02 09:10:14 UTC  APPLY  places=12 changed=6 page_sha256=97ae71b51efec5ea62ff5c46cc191c6c1fc796e43d44b86ece700d789e765b95 answers_sha256=c22a14fd85711d0928cde67cd04ac193a8deb935876762971743138d7557d60c unknown_commands=0
2026-12-02 09:10:14 UTC  DONE  all conditions hold
2026-12-02 09:34:22 UTC  DONE  all conditions hold
```
