# How the run worked: Q100_07_100_053

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q100_07_100_053

Page: cote 100, scan 53. Written by tools/done.py from out/progress.log, 2026-12-02 09:08:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| open | 1 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 2 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:00:34 UTC  PLACES  places=6 pictures=5 his=0 placed_by_map=15
2026-12-02 09:01:51 UTC  CROP  P01 P01_c01.jpg scan_box=205,11,862,216 size=700x218 on=page.jpg
2026-12-02 09:01:51 UTC  CROP  P03 P03_c01.jpg scan_box=264,493,600,592 size=700x206
2026-12-02 09:01:51 UTC  CROP  P05 P05_c01.jpg scan_box=1368,834,1518,904 size=700x327
2026-12-02 09:01:51 UTC  CROP  P14 P14_c01.jpg scan_box=386,1483,611,1574 size=700x283
2026-12-02 09:01:52 UTC  CROP  P15 P15_c01.jpg scan_box=932,1539,1335,1655 size=700x201
2026-12-02 09:02:59 UTC  CROP  P01 P01_c02.jpg scan_box=933,58,1181,138 size=700x226
2026-12-02 09:03:30 UTC  READINGS  places=6 letters=12 seen_sha256=64684207414a148b044b0bb14e6d1886bdf36bfb2b985d59f692020b6e864e79
2026-12-02 09:04:23 UTC  CROP  X01 X01_c01.jpg scan_box=1434,1345,1662,1450 size=700x322 on=G05
2026-12-02 09:04:23 UTC  CROP  P14 P14_c02.jpg scan_box=782,1458,1055,1536 size=700x200
2026-12-02 09:06:58 UTC  APPLY  places=6 changed=4 page_sha256=86cdaee2276c05c2c4128e6b9ec69e364c3cbd0c7812f49a7cf20006af3dff1e answers_sha256=90473b57a3502162240a46bf5188499c93231f979784ce367882cff850fc5cea unknown_commands=0
2026-12-02 09:06:59 UTC  DONE  all conditions hold
2026-12-02 09:08:33 UTC  DONE  all conditions hold
```
