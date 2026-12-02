# How the run worked: Q90_01_90_013

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q90_01_90_013

Page: cote 90, scan 13. Written by tools/done.py from out/progress.log, 2026-12-02 13:22:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 5 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:50:21 UTC  PLACES  places=5 pictures=7 his=0 placed_by_map=23
2026-12-02 12:52:21 UTC  CROP  P01 P01_c01.jpg scan_box=710,2005,879,2089 size=700x348 on=page.jpg
2026-12-02 12:52:21 UTC  CROP  P14 P14_c01.jpg scan_box=826,615,908,663 size=700x410 on=G03
2026-12-02 12:52:21 UTC  CROP  P15 P15_c01.jpg scan_box=152,539,248,612 size=700x532 on=page.jpg
2026-12-02 12:52:22 UTC  CROP  P16 P16_c01.jpg scan_box=1342,300,1416,353 size=700x501 on=G01
2026-12-02 12:52:22 UTC  CROP  P21 P21_c01.jpg scan_box=1224,44,1449,109 size=700x202 on=G01
2026-12-02 12:52:51 UTC  READINGS  places=5 letters=5 seen_sha256=c6e86634d2805c52e59a798f17a1f0d2bf5aa9cb97fa695ee8d13cd35f899edf
2026-12-02 12:53:45 UTC  CROP  P09 P09_c01.jpg scan_box=1353,1235,1448,1304 size=700x508 on=G05
2026-12-02 12:53:45 UTC  CROP  X01 X01_c01.jpg scan_box=45,2032,191,2143 size=700x532 on=page.jpg
2026-12-02 12:56:56 UTC  APPLY  places=5 changed=0 page_sha256=cd5c873f3a51f897c24af945d610c908f60bbf7f546ecb5d85bc0dcf5ba98624 answers_sha256=7b67edb055d7d4f3af92bacb4ccc00715f5baa249ab85d29b77130a93ce29230 unknown_commands=0
2026-12-02 12:56:56 UTC  DONE  all conditions hold
2026-12-02 13:22:08 UTC  DONE  all conditions hold
```
