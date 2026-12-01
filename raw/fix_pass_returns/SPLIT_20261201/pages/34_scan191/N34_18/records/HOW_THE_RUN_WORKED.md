# How the run worked: N34_18_34_191

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_18_34_191

Page: cote 34, scan 191. Written by tools/done.py from out/progress.log, 2026-12-01 18:02:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 1 |
| open | 1 |

| decided by | places |
|---|---|
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 17:47:14 UTC  PLACES  places=6 pictures=3 his=0 placed_by_map=7
2026-12-01 17:47:40 UTC  CROP  P01 P01_c01.jpg scan_box=592,168,917,229 size=700x131
2026-12-01 17:47:41 UTC  CROP  P03 P03_c01.jpg scan_box=664,571,1257,701 size=700x153
2026-12-01 17:47:41 UTC  CROP  P03 P03_c02.jpg scan_box=664,692,1249,759 size=700x80
2026-12-01 17:47:42 UTC  CROP  P10 P10_c01.jpg scan_box=1172,1351,1424,1435 size=700x233
2026-12-01 17:47:42 UTC  CROP  P11 P11_c01.jpg scan_box=351,1509,452,1574 size=700x450
2026-12-01 17:47:43 UTC  CROP  P13 P13_c01.jpg scan_box=1126,1417,1384,1544 size=700x345
2026-12-01 17:47:43 UTC  CROP  P14 P14_c01.jpg scan_box=615,1574,837,1677 size=700x325
2026-12-01 17:48:01 UTC  READINGS  places=6 letters=12 seen_sha256=30d366cfb2c6d5a7fd1695aaa0a39da3ef7dc392b0f7fdd8b4de9369108d76c8
2026-12-01 17:48:35 UTC  APPLY  places=6 changed=5 page_sha256=d8b8576496ef18939baaeac685ee1a678ec0bfba44bad445ba893632dfe7be75 answers_sha256=6063a59d17bf8f8a4295704229904005512e655f28e035c2aef7998129db3d1f unknown_commands=0
2026-12-01 17:48:36 UTC  DONE  all conditions hold
2026-12-01 18:02:39 UTC  DONE  all conditions hold
```
