# How the run worked: FIXA67_83_100

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA67_83_100

Page: cote 83, scan 100. Written by tools/done.py from out/progress.log, 2026-12-01 15:29:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 1 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 11:05:46 UTC  PLACES  places=13 pictures=6 his=0 placed_by_map=0
2026-12-01 11:07:35 UTC  CROP  P02 P02_c01.jpg scan_box=836,310,926,386 size=700x591
2026-12-01 11:07:35 UTC  CROP  P04 P04_c01.jpg scan_box=559,488,762,577 size=700x307
2026-12-01 11:07:35 UTC  CROP  P06 P06_c01.jpg scan_box=1236,571,1430,643 size=700x260
2026-12-01 11:07:36 UTC  CROP  P07 P07_c01.jpg scan_box=1010,952,1230,1058 size=700x337 on=G04
2026-12-01 11:07:36 UTC  CROP  P09 P09_c01.jpg scan_box=981,1222,1267,1299 size=700x188
2026-12-01 11:07:36 UTC  CROP  P10 P10_c01.jpg scan_box=861,1392,1083,1469 size=700x243
2026-12-01 11:07:36 UTC  CROP  P11 P11_c01.jpg scan_box=275,1514,817,1634 size=700x155 on=page.jpg
2026-12-01 11:07:36 UTC  CROP  P11 P11_c02.jpg scan_box=817,1494,1407,1619 size=700x148 on=page.jpg
2026-12-01 11:07:36 UTC  CROP  P12 P12_c01.jpg scan_box=737,1606,1096,1746 size=700x273 on=page.jpg
2026-12-01 11:07:36 UTC  CROP  P12 P12_c02.jpg scan_box=294,1758,713,1886 size=700x214 on=page.jpg
2026-12-01 11:07:36 UTC  CROP  P12 P12_c03.jpg scan_box=673,1845,1232,1981 size=700x170 on=page.jpg
2026-12-01 11:07:37 UTC  CROP  P13 P13_c01.jpg scan_box=772,1992,1231,2064 size=700x110
2026-12-01 11:07:37 UTC  CROP  P05 P05_c01.jpg scan_box=922,486,1206,570 size=700x207
2026-12-01 11:07:37 UTC  CROP  P03 P03_c01.jpg scan_box=295,378,1140,487 size=700x90
2026-12-01 11:08:11 UTC  CROP  P10 P10_c02.jpg scan_box=971,1399,1065,1467 size=700x506
2026-12-01 11:08:11 UTC  CROP  P09 P09_c02.jpg scan_box=644,1240,982,1302 size=700x128
2026-12-01 11:08:11 UTC  CROP  P02 P02_c02.jpg scan_box=267,330,1168,403 size=700x57 on=page.jpg
2026-12-01 11:08:40 UTC  READINGS  places=13 letters=22 seen_sha256=4c24d73c6e7b64a36a2b7c745f8a78e4808cd200c3dc5cb253a1d9e00ced40c6
2026-12-01 11:09:11 UTC  CROP  P12 P12_c04.jpg scan_box=854,1874,896,1930 size=525x700 on=G06
2026-12-01 11:09:11 UTC  CROP  P12 P12_c05.jpg scan_box=960,1875,1090,1937 size=700x334 on=G06
2026-12-01 11:09:12 UTC  CROP  P04 P04_c02.jpg scan_box=679,504,762,571 size=700x565
2026-12-01 11:09:12 UTC  CROP  P03 P03_c02.jpg scan_box=369,391,935,473 size=700x101 on=G02
2026-12-01 15:05:59 UTC  PLACES  places=9 pictures=3 his=0 placed_by_map=9
2026-12-01 15:07:18 UTC  READINGS  places=9 letters=15 seen_sha256=4392479a99a3bde80af1124e16d96e181a85757b5929d8c7e8e178101f8b797f
2026-12-01 15:08:02 UTC  APPLY  places=9 changed=3 page_sha256=1c523c310082c79d7d1cf82d423a3600728936d1a15c5b04abb4f9b4367b1610 answers_sha256=380a59211f750af46e77613e481ea2d2e7db0b923612be552aa6a0355901c601 unknown_commands=0
2026-12-01 15:08:03 UTC  DONE  all conditions hold
2026-12-01 15:29:54 UTC  DONE  all conditions hold
```
