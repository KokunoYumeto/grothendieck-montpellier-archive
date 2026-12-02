# How the run worked: Q11_33_11_046

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q11_33_11_046

Page: cote 11, scan 46. Written by tools/done.py from out/progress.log, 2026-12-02 12:56:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 1 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 8 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:31:56 UTC  PLACES  places=15 pictures=7 his=0 placed_by_map=13
2026-12-02 12:33:14 UTC  CROP  P02 P02_c01.jpg scan_box=978,57,1147,120 size=700x261
2026-12-02 12:33:14 UTC  CROP  P05 P05_c01.jpg scan_box=900,138,984,189 size=700x425
2026-12-02 12:33:14 UTC  CROP  P06 P06_c01.jpg scan_box=602,210,689,282 size=700x579
2026-12-02 12:33:14 UTC  CROP  P06 P06_c02.jpg scan_box=911,194,1049,277 size=700x421
2026-12-02 12:33:14 UTC  CROP  P07 P07_c01.jpg scan_box=661,386,1109,471 size=700x133
2026-12-02 12:33:15 UTC  CROP  P08 P08_c01.jpg scan_box=906,478,1339,552 size=700x120
2026-12-02 12:33:15 UTC  CROP  P09 P09_c01.jpg scan_box=1363,490,1485,544 size=700x310
2026-12-02 12:33:15 UTC  CROP  P10 P10_c01.jpg scan_box=727,656,1033,733 size=700x176
2026-12-02 12:33:15 UTC  CROP  P11 P11_c01.jpg scan_box=636,889,1088,1021 size=700x204
2026-12-02 12:33:15 UTC  CROP  P11 P11_c02.jpg scan_box=649,1179,1085,1279 size=700x161
2026-12-02 12:33:15 UTC  CROP  P11 P11_c03.jpg scan_box=917,1179,1511,1315 size=700x160
2026-12-02 12:33:16 UTC  CROP  P12 P12_c01.jpg scan_box=543,1616,1098,1697 size=700x102
2026-12-02 12:33:16 UTC  CROP  P12 P12_c02.jpg scan_box=806,1731,1157,1857 size=700x251
2026-12-02 12:33:16 UTC  CROP  P13 P13_c01.jpg scan_box=816,1929,1264,2031 size=700x159
2026-12-02 12:33:16 UTC  CROP  P13 P13_c02.jpg scan_box=795,2063,1396,2197 size=700x156
2026-12-02 12:33:16 UTC  CROP  P14 P14_c01.jpg scan_box=1150,9,1697,69 size=700x77 on=G01
2026-12-02 12:33:17 UTC  CROP  P17 P17_c01.jpg scan_box=1153,1397,1480,1646 size=700x533 on=G04
2026-12-02 12:33:17 UTC  CROP  P19 P19_c01.jpg scan_box=1489,2088,1716,2207 size=700x367 on=G05
2026-12-02 12:34:07 UTC  READINGS  places=15 letters=29 seen_sha256=fe938f6b9333c6d74e13c4cb43c7a07049c211fc0b0cb5e1d80cf833c5906c1e
2026-12-02 12:35:56 UTC  CROP  P12 P12_c03.jpg scan_box=989,1676,1257,1742 size=700x172
2026-12-02 12:37:36 UTC  APPLY  places=15 changed=5 page_sha256=12e5358de85b230fd43cf43d171301c99ead029baa60908400afddcf074d2e04 answers_sha256=17b13312438a37e07cbffc140db213fd8ec60dbad934d1401a0b90450d0c598a unknown_commands=0
2026-12-02 12:37:37 UTC  DONE  all conditions hold
2026-12-02 12:53:02 UTC  APPLY  places=15 changed=5 page_sha256=12e5358de85b230fd43cf43d171301c99ead029baa60908400afddcf074d2e04 answers_sha256=0b72de078344097fed1d158b644cde37b4b261ab13b7e15532018d0c5a470e96 unknown_commands=0
2026-12-02 12:53:02 UTC  DONE  all conditions hold
2026-12-02 12:56:00 UTC  DONE  all conditions hold
```
