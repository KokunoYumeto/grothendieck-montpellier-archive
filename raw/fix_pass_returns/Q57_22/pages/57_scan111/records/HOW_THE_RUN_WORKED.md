# How the run worked: Q57_22_57_111

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_22_57_111

Page: cote 57, scan 111. Written by tools/done.py from out/progress.log, 2026-12-03 15:23:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 1 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:17:34 UTC  PLACES  places=9 pictures=3 his=0 placed_by_map=11
2026-12-03 15:18:51 UTC  CROP  P01 P01_c01.jpg scan_box=882,98,1142,196 size=700x264
2026-12-03 15:18:51 UTC  CROP  P02 P02_c01.jpg scan_box=324,217,486,296 size=700x341
2026-12-03 15:18:52 UTC  CROP  P03 P03_c01.jpg scan_box=427,314,784,413 size=700x194
2026-12-03 15:18:52 UTC  CROP  P04 P04_c01.jpg scan_box=1357,456,1559,531 size=700x260
2026-12-03 15:18:52 UTC  CROP  P05 P05_c01.jpg scan_box=527,613,891,751 size=700x265
2026-12-03 15:18:52 UTC  CROP  P06 P06_c01.jpg scan_box=1008,1635,1204,1731 size=700x343
2026-12-03 15:18:52 UTC  CROP  P09 P09_c01.jpg scan_box=747,1841,937,1939 size=700x361
2026-12-03 15:18:53 UTC  CROP  P10 P10_c01.jpg scan_box=1067,1922,1590,2011 size=700x119
2026-12-03 15:18:53 UTC  CROP  P11 P11_c01.jpg scan_box=1166,1984,1440,2069 size=700x217
2026-12-03 15:18:53 UTC  CROP  P12 P12_c01.jpg scan_box=140,1473,411,1565 size=700x238 on=G02
2026-12-03 15:18:53 UTC  CROP  P13 P13_c01.jpg scan_box=507,1618,815,2046 size=504x700 on=G02
2026-12-03 15:20:37 UTC  READINGS  places=9 letters=18 seen_sha256=289d2562ac3b51396ac45413cdbf42a765b56d01c47a3d834885967b0386df5a
2026-12-03 15:21:56 UTC  CROP  P12 P12_c02.jpg scan_box=512,1734,806,2004 size=700x643 on=G02
2026-12-03 15:21:56 UTC  CROP  X01 X01_c01.jpg scan_box=120,1813,483,2088 size=700x530 on=G02
2026-12-03 15:23:25 UTC  APPLY  places=9 changed=5 page_sha256=ddc935743d7c44b9e9de8f16eee17959eef2592ff8f65990fc4574f0995d2ae1 answers_sha256=b34b771f4b555dbb936b149e5504fe6dd022c34ea27861ebf4a659dfa9f7a6f6 unknown_commands=0
2026-12-03 15:23:25 UTC  DONE  all conditions hold
```
