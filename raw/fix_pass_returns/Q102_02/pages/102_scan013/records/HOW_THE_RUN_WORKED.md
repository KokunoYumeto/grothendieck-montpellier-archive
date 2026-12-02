# How the run worked: Q102_02_102_013

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q102_02_102_013

Page: cote 102, scan 13. Written by tools/done.py from out/progress.log, 2026-12-02 09:53:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:30:20 UTC  PLACES  places=10 pictures=2 his=0 placed_by_map=10
2026-12-02 09:31:15 UTC  CROP  P01 P01_c01.jpg scan_box=323,314,487,438 size=700x529
2026-12-02 09:31:15 UTC  CROP  P01 P01_c02.jpg scan_box=182,85,381,189 size=700x366
2026-12-02 09:31:15 UTC  CROP  P02 P02_c01.jpg scan_box=832,91,1295,193 size=700x154
2026-12-02 09:31:15 UTC  CROP  P03 P03_c01.jpg scan_box=1230,306,1567,394 size=700x183
2026-12-02 09:31:15 UTC  CROP  P04 P04_c01.jpg scan_box=1168,393,1303,474 size=700x420
2026-12-02 09:31:15 UTC  CROP  P05 P05_c01.jpg scan_box=1194,481,1332,574 size=700x472
2026-12-02 09:31:16 UTC  CROP  P06 P06_c01.jpg scan_box=915,821,1280,886 size=700x125
2026-12-02 09:31:16 UTC  CROP  P07 P07_c01.jpg scan_box=494,929,737,1017 size=700x253
2026-12-02 09:31:16 UTC  CROP  P08 P08_c01.jpg scan_box=214,1042,739,1130 size=700x117
2026-12-02 09:31:16 UTC  CROP  P09 P09_c01.jpg scan_box=881,1118,1116,1209 size=700x271
2026-12-02 09:31:16 UTC  CROP  P10 P10_c01.jpg scan_box=125,1289,996,1488 size=700x160 on=page.jpg
2026-12-02 09:32:20 UTC  READINGS  places=10 letters=19 seen_sha256=15db6b300ec13cd0f41b42ffc73bb85a99a5ae3b445ec0403ba67708d5891fe0
2026-12-02 09:32:55 UTC  CROP  P10 P10_c02.jpg scan_box=896,1384,1595,1587 size=700x203 on=page.jpg
2026-12-02 09:39:28 UTC  APPLY  places=10 changed=6 page_sha256=7396c686963cec19a361a1bc2a853d61de27819c7613dd083913829fdd19518f answers_sha256=bc0c58c672df5af7241eb253e9d0eea69aa3fc644e210fa529f9f611c661e71c unknown_commands=0
2026-12-02 09:39:28 UTC  DONE  all conditions hold
2026-12-02 09:47:21 UTC  APPLY  places=10 changed=6 page_sha256=7396c686963cec19a361a1bc2a853d61de27819c7613dd083913829fdd19518f answers_sha256=44749618b12f68c36d19241cd4b7030026d51d0e8e2ddecac5c6417284407380 unknown_commands=0
2026-12-02 09:47:21 UTC  DONE  all conditions hold
2026-12-02 09:50:13 UTC  DONE  all conditions hold
2026-12-02 09:53:01 UTC  DONE  all conditions hold
```
