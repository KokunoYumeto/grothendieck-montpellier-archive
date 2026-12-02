# How the run worked: Q64_08_64_108

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_08_64_108

Page: cote 64, scan 108. Written by tools/done.py from out/progress.log, 2026-12-02 13:41:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 2 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 3 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:59:06 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=25
2026-12-02 13:00:07 UTC  CROP  P03 P03_c01.jpg scan_box=1121,268,1379,355 size=700x236
2026-12-02 13:00:07 UTC  CROP  P03 P03_c02.jpg scan_box=1120,348,1354,411 size=700x188
2026-12-02 13:00:08 UTC  CROP  P05 P05_c01.jpg scan_box=677,462,888,593 size=700x435
2026-12-02 13:00:09 UTC  CROP  P09 P09_c01.jpg scan_box=774,720,983,800 size=700x268
2026-12-02 13:00:09 UTC  CROP  P10 P10_c01.jpg scan_box=655,848,949,938 size=700x214
2026-12-02 13:00:09 UTC  CROP  P11 P11_c01.jpg scan_box=433,961,707,1078 size=700x299
2026-12-02 13:00:10 UTC  CROP  P11 P11_c02.jpg scan_box=785,948,941,1058 size=700x494
2026-12-02 13:00:10 UTC  CROP  P16 P16_c01.jpg scan_box=1219,1363,1646,1461 size=700x161
2026-12-02 13:00:10 UTC  CROP  P19 P19_c01.jpg scan_box=562,1763,672,1868 size=700x668
2026-12-02 13:00:11 UTC  CROP  P20 P20_c01.jpg scan_box=200,1912,582,2073 size=700x295
2026-12-02 13:00:11 UTC  CROP  P21 P21_c01.jpg scan_box=246,2069,589,2164 size=700x194
2026-12-02 13:02:29 UTC  READINGS  places=9 letters=18 seen_sha256=a87a7b4cbd47c9000fd63651b3ec8567be671f68f3853c235da05a389184960c
2026-12-02 13:03:57 UTC  CROP  X01 X01_c01.jpg scan_box=970,392,1151,482 size=700x348 on=G01
2026-12-02 13:03:58 UTC  CROP  X02 X02_c01.jpg scan_box=1226,380,1432,472 size=700x313 on=G01
2026-12-02 13:03:58 UTC  CROP  X03 X03_c01.jpg scan_box=1128,1137,1375,1236 size=700x281 on=G02
2026-12-02 13:05:18 UTC  APPLY  places=9 changed=6 page_sha256=c2a4d7bd15bdc427cb6cdcccf9a773a8e701286f17ddcc618218f7b8a9db7b0e answers_sha256=5914c009d526f18f06701bb9f6bbe7e5364010501107ea17edb5fb87fcb4d36e unknown_commands=0
2026-12-02 13:05:18 UTC  DONE  all conditions hold
2026-12-02 13:36:27 UTC  APPLY  places=9 changed=6 page_sha256=c2a4d7bd15bdc427cb6cdcccf9a773a8e701286f17ddcc618218f7b8a9db7b0e answers_sha256=a4efa78175f39908db45f20887240213169883bcc2b05667059ba31113f4fc56 unknown_commands=0
2026-12-02 13:36:27 UTC  DONE  all conditions hold
2026-12-02 13:41:20 UTC  DONE  all conditions hold
```
