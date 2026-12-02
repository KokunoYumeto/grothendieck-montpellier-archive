# How the run worked: Q59_03_59_023

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q59_03_59_023

Page: cote 59, scan 23. Written by tools/done.py from out/progress.log, 2026-12-02 13:13:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 3 |
| open | 1 |

| decided by | places |
|---|---|
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:56:59 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=25
2026-12-02 12:57:40 UTC  CROP  P02 P02_c01.jpg scan_box=1468,86,1620,153 size=700x309
2026-12-02 12:57:41 UTC  CROP  P05 P05_c01.jpg scan_box=381,255,538,306 size=700x227
2026-12-02 12:57:41 UTC  CROP  P08 P08_c01.jpg scan_box=827,430,903,482 size=700x479
2026-12-02 12:57:41 UTC  CROP  P10 P10_c01.jpg scan_box=591,683,870,744 size=700x153
2026-12-02 12:57:41 UTC  CROP  P11 P11_c01.jpg scan_box=677,710,890,809 size=700x325
2026-12-02 12:57:42 UTC  CROP  P11 P11_c02.jpg scan_box=1046,736,1272,811 size=700x232
2026-12-02 12:57:42 UTC  CROP  P20 P20_c01.jpg scan_box=635,1587,928,1661 size=700x177
2026-12-02 12:57:42 UTC  CROP  P23 P23_c01.jpg scan_box=936,1932,1120,1995 size=700x240
2026-12-02 12:57:42 UTC  CROP  P25 P25_c01.jpg scan_box=1353,2002,1615,2062 size=700x160
2026-12-02 12:58:25 UTC  READINGS  places=8 letters=15 seen_sha256=fd874fc5aa872997b96f75ce96a9e3d29700fdb656c0fefdad401a5e097586ba
2026-12-02 12:59:43 UTC  APPLY  places=8 changed=4 page_sha256=0f60d0d2d64d30aacda4d1deffcefa36867c36c2c972af2ea684bef3c9ed45f4 answers_sha256=adac3b1bc44f8d36993f8b97284a57636e52f7cbabd97e0206ceb15a24a2f6ab unknown_commands=0
2026-12-02 12:59:43 UTC  DONE  all conditions hold
2026-12-02 13:13:43 UTC  DONE  all conditions hold
```
