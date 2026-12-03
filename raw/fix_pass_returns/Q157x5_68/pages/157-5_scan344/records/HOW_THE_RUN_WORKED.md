# How the run worked: Q157x5_68_157-5_344

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_68_157-5_344

Page: cote 157-5, scan 344. Written by tools/done.py from out/progress.log, 2026-12-03 15:57:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 1 |

| decided by | places |
|---|---|
| PAGE | 2 |
| SKELETON | 2 |

| confidence | places |
|---|---|
| high | 2 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| changed, without a close-up | 1 |

Changed without a close-up: X01 (none (G01 x0.72)).

## The log

```
2026-12-03 15:52:51 UTC  PLACES  places=4 pictures=3 his=0 placed_by_map=15
2026-12-03 15:53:52 UTC  CROP  P06 P06_c01.jpg scan_box=590,866,758,960 size=700x392
2026-12-03 15:53:52 UTC  CROP  P09 P09_c01.jpg scan_box=627,1466,949,1610 size=700x313
2026-12-03 15:53:52 UTC  CROP  P09 P09_c02.jpg scan_box=918,1460,1220,1635 size=700x406
2026-12-03 15:53:53 UTC  CROP  P12 P12_c01.jpg scan_box=286,1967,431,2036 size=700x333
2026-12-03 15:53:53 UTC  CROP  P15 P15_c01.jpg scan_box=424,2061,701,2159 size=700x248
2026-12-03 15:54:45 UTC  CROP  P02 P02_c01.jpg scan_box=151,287,634,411 size=700x180 on=page.jpg
2026-12-03 15:54:55 UTC  READINGS  places=4 letters=4 seen_sha256=c5c7a7ba267fff43c7433cdbe2b52a6125a46dedff29d3425fb4b0803342fe60
2026-12-03 15:57:22 UTC  APPLY  places=4 changed=5 page_sha256=9f06cdb6337580729b0eaaa9a6a5181d59c37abb3001607a6f8852b843c9dec8 answers_sha256=d864132d23c9131310abdaa6de9603b827172d19a0b76d02ddbf37ecf481ac9b unknown_commands=0
2026-12-03 15:57:22 UTC  DONE  all conditions hold
2026-12-03 15:57:53 UTC  DONE  all conditions hold
```
