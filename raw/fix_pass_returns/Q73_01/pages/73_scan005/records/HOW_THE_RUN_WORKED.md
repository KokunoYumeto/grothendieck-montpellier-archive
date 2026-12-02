# How the run worked: Q73_01_73_005

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q73_01_73_005

Page: cote 73, scan 5. Written by tools/done.py from out/progress.log, 2026-12-02 12:12:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:49:59 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=13
2026-12-02 11:51:28 UTC  CROP  P01 P01_c01.jpg scan_box=123,33,672,119 size=700x110
2026-12-02 11:51:28 UTC  CROP  P01 P01_c02.jpg scan_box=180,136,448,290 size=700x402
2026-12-02 11:51:28 UTC  CROP  P01 P01_c03.jpg scan_box=447,135,767,287 size=700x332
2026-12-02 11:51:29 UTC  CROP  P02 P02_c01.jpg scan_box=1005,207,1371,278 size=700x136
2026-12-02 11:51:29 UTC  CROP  P04 P04_c01.jpg scan_box=973,304,1083,393 size=700x566
2026-12-02 11:51:29 UTC  CROP  P08 P08_c01.jpg scan_box=1102,564,1316,631 size=700x219
2026-12-02 11:51:29 UTC  CROP  P09 P09_c01.jpg scan_box=185,676,410,807 size=700x408
2026-12-02 11:51:29 UTC  CROP  P11 P11_c01.jpg scan_box=780,1214,1419,1339 size=700x137 on=G04
2026-12-02 11:51:29 UTC  CROP  P12 P12_c01.jpg scan_box=145,1279,424,1524 size=700x615
2026-12-02 11:51:29 UTC  CROP  P12 P12_c02.jpg scan_box=434,1416,869,1541 size=700x201
2026-12-02 11:51:30 UTC  CROP  P13 P13_c01.jpg scan_box=197,1601,572,1743 size=700x265
2026-12-02 11:51:30 UTC  CROP  P13 P13_c02.jpg scan_box=235,1857,715,2039 size=700x265
2026-12-02 11:51:30 UTC  CROP  P14 P14_c01.jpg scan_box=1222,421,1676,603 size=700x281 on=G02
2026-12-02 11:51:30 UTC  CROP  P14 P14_c02.jpg scan_box=24,2235,120,2336 size=665x700 on=page.jpg
2026-12-02 11:52:47 UTC  CROP  P05 P05_c01.jpg scan_box=262,415,359,462 size=700x339
2026-12-02 11:53:13 UTC  READINGS  places=10 letters=20 seen_sha256=61c423192506e0dc9a4fc330059702f392cab8865f396dcb02a3dab730d1d166
2026-12-02 11:58:09 UTC  APPLY  places=10 changed=6 page_sha256=3f128dc3075020af610729ffb8d66297caf142f98bac93007f647f4861f54ebb answers_sha256=4aaa903866ccace843148e0b165517086b5b2d1396028e973b87bd28832a2f53 unknown_commands=0
2026-12-02 11:58:10 UTC  DONE  all conditions hold
2026-12-02 12:12:27 UTC  DONE  all conditions hold
```
