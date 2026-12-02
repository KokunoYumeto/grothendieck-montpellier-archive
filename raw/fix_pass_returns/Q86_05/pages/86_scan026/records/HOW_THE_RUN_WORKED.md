# How the run worked: Q86_05_86_026

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q86_05_86_026

Page: cote 86, scan 26. Written by tools/done.py from out/progress.log, 2026-12-02 12:23:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 1 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:45:52 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=19
2026-12-02 11:46:37 UTC  CROP  P02 P02_c01.jpg scan_box=1512,204,1613,298 size=700x651
2026-12-02 11:46:37 UTC  CROP  P02 P02_c02.jpg scan_box=387,301,743,449 size=700x291
2026-12-02 11:46:37 UTC  CROP  P03 P03_c01.jpg scan_box=477,525,593,623 size=700x591
2026-12-02 11:46:38 UTC  CROP  P07 P07_c01.jpg scan_box=1202,920,1382,1047 size=700x494
2026-12-02 11:46:38 UTC  CROP  P08 P08_c01.jpg scan_box=684,1062,967,1138 size=700x188
2026-12-02 11:46:38 UTC  CROP  P11 P11_c01.jpg scan_box=1143,1306,1470,1446 size=700x300
2026-12-02 11:46:38 UTC  CROP  P11 P11_c02.jpg scan_box=1208,1434,1654,1582 size=700x232
2026-12-02 11:46:39 UTC  CROP  P13 P13_c01.jpg scan_box=973,1654,1084,1746 size=700x580 on=G04
2026-12-02 11:46:39 UTC  CROP  P15 P15_c01.jpg scan_box=654,1875,735,1966 size=623x700
2026-12-02 11:46:39 UTC  CROP  P17 P17_c01.jpg scan_box=271,1982,566,2072 size=700x214
2026-12-02 11:47:13 UTC  CROP  P11 P11_c03.jpg scan_box=788,1435,1046,1530 size=700x258
2026-12-02 11:47:40 UTC  READINGS  places=8 letters=15 seen_sha256=3b617ecbe95cffc7aec9ea2d2a1c9eca259d4ca3e386e304c376247e82fbe578
2026-12-02 11:48:42 UTC  APPLY  places=8 changed=1 page_sha256=8f35bf45e49b7a6e8be1f116becbdb2ed21096ad4398e56032d867e90208d4e4 answers_sha256=30f3923bde46077cb6759b79518d368f066534c441b159ba42163e116dfe350f unknown_commands=0
2026-12-02 11:48:42 UTC  DONE  all conditions hold
2026-12-02 12:23:19 UTC  DONE  all conditions hold
```
