# How the run worked: Q33_09_33_174

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q33_09_33_174

Page: cote 33, scan 174. Written by tools/done.py from out/progress.log, 2026-12-02 14:17:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 2 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PLAIN | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:12:17 UTC  PLACES  places=5 pictures=1 his=0 placed_by_map=4
2026-12-02 13:13:16 UTC  CROP  P01 P01_c01.jpg scan_box=754,172,1076,250 size=700x170
2026-12-02 13:13:16 UTC  CROP  P01 P01_c02.jpg scan_box=1134,180,1401,255 size=700x197
2026-12-02 13:13:16 UTC  CROP  P02 P02_c01.jpg scan_box=1220,258,1298,307 size=700x440
2026-12-02 13:13:16 UTC  CROP  P03 P03_c01.jpg scan_box=187,344,355,410 size=700x275
2026-12-02 13:13:17 UTC  CROP  P04 P04_c01.jpg scan_box=318,403,425,446 size=700x281
2026-12-02 13:13:17 UTC  CROP  P07 P07_c01.jpg scan_box=90,353,173,436 size=700x700 on=page.jpg
2026-12-02 13:13:17 UTC  CROP  P07 P07_c02.jpg scan_box=1199,605,1274,699 size=559x700 on=page.jpg
2026-12-02 13:13:55 UTC  READINGS  places=5 letters=9 seen_sha256=78b5c9d7adadc52c260e24381e432a938ffffbf2be4ba740e9904c9e0de15852
2026-12-02 13:16:13 UTC  APPLY  places=5 changed=2 page_sha256=2378d310cb8fd17f76377a5645abf1c4ad313c0d7daf290f25c972618afc7e55 answers_sha256=112263a29f1d38b74df7b12be5c6e9a9a0b4d04a4b39818869a998fffe98b8ff unknown_commands=0
2026-12-02 13:16:13 UTC  DONE  all conditions hold
2026-12-02 13:51:33 UTC  APPLY  places=5 changed=2 page_sha256=2378d310cb8fd17f76377a5645abf1c4ad313c0d7daf290f25c972618afc7e55 answers_sha256=39e840b92f8702a04062f5b2648da1a44874f3b3e25c20006b591d5008c1c7ce unknown_commands=0
2026-12-02 13:51:33 UTC  DONE  all conditions hold
2026-12-02 14:17:51 UTC  DONE  all conditions hold
```
