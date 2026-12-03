# How the run worked: Q100_11_100_042

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q100_11_100_042

Page: cote 100, scan 42. Written by tools/done.py from out/progress.log, 2026-12-03 19:00:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 3 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 4 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

3 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |
| medium | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:56:14 UTC  PLACES  places=3 pictures=6 his=0 placed_by_map=6
2026-12-03 18:56:56 UTC  CROP  P03 P03_c01.jpg scan_box=825,325,954,384 size=700x320 on=G02
2026-12-03 18:56:56 UTC  CROP  P06 P06_c01.jpg scan_box=1311,1440,1517,1508 size=700x231
2026-12-03 18:56:56 UTC  CROP  P08 P08_c01.jpg scan_box=1408,1651,1669,1710 size=700x158
2026-12-03 18:57:38 UTC  CROP  P04 P04_c01.jpg scan_box=912,465,1259,538 size=700x147 on=page.jpg
2026-12-03 18:58:33 UTC  READINGS  places=3 letters=3 seen_sha256=7ca6c9da1bd4518b8520092bc3d0e7758de2f883e21ced9cb1b7ac68028d6933
2026-12-03 18:59:22 UTC  CROP  P10 P10_c01.jpg scan_box=608,1928,803,1990 size=700x223
2026-12-03 19:00:18 UTC  APPLY  places=3 changed=2 page_sha256=ff0f7fc9f811188084d91b7b7b13a4f4998a3257335d6b9af3bf53d99d3645c9 answers_sha256=f9de3830103e48a8124de102ec75a6d586a7242ef7c0f407beaba7e3a11087e5 unknown_commands=0
2026-12-03 19:00:18 UTC  DONE  all conditions hold
```
