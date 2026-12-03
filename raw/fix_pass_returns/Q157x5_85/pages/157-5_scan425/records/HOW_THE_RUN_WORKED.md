# How the run worked: Q157x5_85_157-5_425

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_85_157-5_425

Page: cote 157-5, scan 425. Written by tools/done.py from out/progress.log, 2026-12-03 16:18:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:41:44 UTC  PLACES  places=7 pictures=3 his=0 placed_by_map=9
2026-12-03 15:42:30 UTC  CROP  P01 P01_c01.jpg scan_box=652,295,733,372 size=700x665
2026-12-03 15:42:30 UTC  CROP  P02 P02_c01.jpg scan_box=436,672,592,765 size=700x417
2026-12-03 15:42:30 UTC  CROP  P04 P04_c01.jpg scan_box=685,745,831,853 size=700x518
2026-12-03 15:42:30 UTC  CROP  P05 P05_c01.jpg scan_box=229,1293,776,1418 size=700x160
2026-12-03 15:42:30 UTC  CROP  P06 P06_c01.jpg scan_box=571,1913,811,2015 size=700x298 on=G03
2026-12-03 15:42:31 UTC  CROP  P07 P07_c01.jpg scan_box=632,1990,925,2078 size=700x210
2026-12-03 15:42:31 UTC  CROP  P09 P09_c01.jpg scan_box=1361,2088,1627,2202 size=700x300
2026-12-03 15:43:41 UTC  READINGS  places=7 letters=7 seen_sha256=03b4c234c9a8bb6bc30d39ed2ceaa94a080dd38176b4f501e0b16492bf1d5bc6
2026-12-03 15:45:21 UTC  CROP  P07 P07_c02.jpg scan_box=287,1973,571,2060 size=700x214
2026-12-03 15:46:52 UTC  APPLY  places=7 changed=7 page_sha256=d512fd6f3bbc4fc0d489dcd7bb1fa717980612b6a42c2c9e501cd4f803fb19f3 answers_sha256=afceedbd0930707b9f5046789fb6f8c959d910816f93178523c9aa31bfb94d7f unknown_commands=0
2026-12-03 15:46:52 UTC  DONE  all conditions hold
2026-12-03 16:07:24 UTC  APPLY  places=7 changed=8 page_sha256=f201dae362e7755752a473cc184a4b03c91e47abd730827ad445404a0bc23b5c answers_sha256=34e874111a5b279129875a3ed15fb470b56b774200276d1652cb15fcfd5a572b unknown_commands=0
2026-12-03 16:07:24 UTC  DONE  all conditions hold
2026-12-03 16:18:12 UTC  DONE  all conditions hold
```
