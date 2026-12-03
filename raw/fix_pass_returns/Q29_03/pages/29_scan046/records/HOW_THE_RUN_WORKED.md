# How the run worked: Q29_03_29_046

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_03_29_046

Page: cote 29, scan 46. Written by tools/done.py from out/progress.log, 2026-12-03 15:28:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 1 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SENSE | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:24:41 UTC  PLACES  places=4 pictures=4 his=0 placed_by_map=4
2026-12-03 15:25:27 UTC  CROP  P02 P02_c01.jpg scan_box=881,396,1086,476 size=700x273
2026-12-03 15:25:28 UTC  CROP  P02 P02_c02.jpg scan_box=1352,497,1603,582 size=700x237
2026-12-03 15:25:28 UTC  CROP  P03 P03_c01.jpg scan_box=1109,1418,1240,1509 size=700x486
2026-12-03 15:25:28 UTC  CROP  P03 P03_c02.jpg scan_box=462,1367,582,1450 size=700x484
2026-12-03 15:25:29 UTC  CROP  P04 P04_c01.jpg scan_box=566,1708,756,1798 size=700x332
2026-12-03 15:25:29 UTC  CROP  P04 P04_c02.jpg scan_box=1227,1651,1516,1774 size=700x298
2026-12-03 15:25:54 UTC  READINGS  places=4 letters=7 seen_sha256=9207f6c114c201be96289db9a5a471d7f0078678b59fb1328c012318325b4bd6
2026-12-03 15:26:14 UTC  CROP  P01 P01_c01.jpg scan_box=1019,85,1137,166 size=700x481
2026-12-03 15:27:45 UTC  APPLY  places=4 changed=4 page_sha256=02f9a082a40ca86431f1f6f6ec9f529a65fcb07b30873c3ad73091423b52f00b answers_sha256=b57452dda18847842dafb48f43c5e90a8448b7d863a99b7d6b567c0ab5758e39 unknown_commands=1
2026-12-03 15:27:45 UTC  DONE  all conditions hold
2026-12-03 15:28:03 UTC  APPLY  places=4 changed=4 page_sha256=962206d822c22ca740fe93ce598a4eaa835d9f9adce4cff0635960710776d091 answers_sha256=4dbba00961bc8908453e15eac365cbc12b6ab87282b393fe9f50126d3eed7f7e unknown_commands=0
2026-12-03 15:28:03 UTC  DONE  all conditions hold
```
