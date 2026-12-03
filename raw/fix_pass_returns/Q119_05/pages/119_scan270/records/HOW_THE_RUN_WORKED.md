# How the run worked: Q119_05_119_270

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q119_05_119_270

Page: cote 119, scan 270. Written by tools/done.py from out/progress.log, 2026-12-03 08:51:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 3 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 2 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

3 places listed.

| by choice | places |
|---|---|
| a letter | 3 |

| decided by | places |
|---|---|
| SKELETON | 3 |

| confidence | places |
|---|---|
| high | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, without a close-up | 3 |

Changed without a close-up: P10 (none (G03 x1.00)), P16 (none (G05 x1.00)), P22 (none (G07 x1.00)).

## The log

```
2026-12-03 08:33:03 UTC  PLACES  places=3 pictures=7 his=0 placed_by_map=22
2026-12-03 08:40:13 UTC  CROP  X90 X90_c01.jpg scan_box=1131,626,1382,681 size=700x153 on=G02
2026-12-03 08:40:13 UTC  CROP  X91 X91_c01.jpg scan_box=819,1081,945,1131 size=700x278 on=G04
2026-12-03 08:40:33 UTC  READINGS  places=3 letters=6 seen_sha256=dd267ce5659d688eba01130ac3534a856a691575326769a3e75071cd6fbab49c
2026-12-03 08:44:32 UTC  APPLY  places=3 changed=3 page_sha256=6d090fd2fdbadcd415770c6d2821bb7ca144bf632f0431ea5ce8c4ae326de7ce answers_sha256=134bc4bb6207aadcced44f565ac7ed8b35e0ae27f4147db61a44652e5bf56898 unknown_commands=0
2026-12-03 08:44:32 UTC  DONE  all conditions hold
2026-12-03 08:51:25 UTC  DONE  all conditions hold
```
