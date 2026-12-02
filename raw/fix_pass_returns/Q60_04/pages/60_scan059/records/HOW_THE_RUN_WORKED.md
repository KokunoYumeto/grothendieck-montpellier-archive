# How the run worked: Q60_04_60_059

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q60_04_60_059

Page: cote 60, scan 59. Written by tools/done.py from out/progress.log, 2026-12-02 13:34:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 5 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 3 |

| decided by | places |
|---|---|
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:50:05 UTC  PLACES  places=4 pictures=2 his=0 placed_by_map=4
2026-12-02 12:51:03 UTC  CROP  P01 P01_c01.jpg scan_box=1114,91,1351,147 size=700x165
2026-12-02 12:51:03 UTC  CROP  P02 P02_c01.jpg scan_box=249,181,487,266 size=700x250
2026-12-02 12:51:03 UTC  CROP  P03 P03_c01.jpg scan_box=975,303,1071,399 size=700x700
2026-12-02 12:51:03 UTC  CROP  P03 P03_c02.jpg scan_box=1080,314,1194,401 size=700x534
2026-12-02 12:51:03 UTC  CROP  P04 P04_c01.jpg scan_box=931,546,1168,638 size=700x272 on=page.jpg
2026-12-02 12:51:43 UTC  READINGS  places=4 letters=5 seen_sha256=f9751ea3ab3a63538279f86b0e6995c6c31ffed78f9492eb7fec025dd4b9f1cb
2026-12-02 12:53:43 UTC  APPLY  places=4 changed=3 page_sha256=153a2db9fd26d344bd2825a6b9f072ace1aa907067c6a386ab5ca8ccae95f91b answers_sha256=866a9f481fb9fceb93619769ff4e7bb454e291ac26c1ef0eabc2bb4829b55d06 unknown_commands=0
2026-12-02 12:53:43 UTC  DONE  all conditions hold
2026-12-02 13:31:30 UTC  DONE  all conditions hold
2026-12-02 13:34:39 UTC  DONE  all conditions hold
```
