# How the run worked: Q138_08_138_042

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q138_08_138_042

Page: cote 138, scan 42. Written by tools/done.py from out/progress.log, 2026-12-02 13:27:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:52:23 UTC  PLACES  places=7 pictures=3 his=0 placed_by_map=8
2026-12-02 12:53:52 UTC  CROP  P02 P02_c01.jpg scan_box=126,89,489,201 size=700x216
2026-12-02 12:53:52 UTC  CROP  P02 P02_c02.jpg scan_box=128,196,497,281 size=700x161
2026-12-02 12:53:52 UTC  CROP  P03 P03_c01.jpg scan_box=132,281,291,378 size=700x427
2026-12-02 12:53:53 UTC  CROP  P03 P03_c02.jpg scan_box=483,290,809,436 size=700x313
2026-12-02 12:53:53 UTC  CROP  P04 P04_c01.jpg scan_box=229,446,591,604 size=700x306
2026-12-02 12:53:53 UTC  CROP  P06 P06_c01.jpg scan_box=140,729,258,825 size=700x569
2026-12-02 12:53:53 UTC  CROP  P07 P07_c01.jpg scan_box=372,731,831,831 size=700x153
2026-12-02 12:53:54 UTC  CROP  P07 P07_c02.jpg scan_box=1154,735,1594,941 size=700x328
2026-12-02 12:53:54 UTC  CROP  P08 P08_c01.jpg scan_box=196,1022,330,1139 size=700x611
2026-12-02 12:53:54 UTC  CROP  P08 P08_c02.jpg scan_box=903,934,1307,1036 size=700x177
2026-12-02 12:53:54 UTC  CROP  P08 P08_c03.jpg scan_box=1308,950,1635,1128 size=700x381
2026-12-02 12:53:54 UTC  CROP  P09 P09_c01.jpg scan_box=572,59,1073,294 size=700x328
2026-12-02 12:54:55 UTC  CROP  P08 P08_c04.jpg scan_box=377,930,585,1038 size=700x363
2026-12-02 12:55:35 UTC  READINGS  places=7 letters=14 seen_sha256=08540bb8b3cf2887d577c8cd6e5db95188b8d8052af7824282d4916efeb6cd3b
2026-12-02 12:58:54 UTC  APPLY  places=7 changed=5 page_sha256=3e72f6aae48c1729975e213604b6a138930d866abd38f852737b02d2f1640923 answers_sha256=2c8c6a98babcf6aadacefb634f36ef9a24edbe80330f4815510180238e5efb93 unknown_commands=0
2026-12-02 12:58:55 UTC  DONE  all conditions hold
2026-12-02 13:27:31 UTC  DONE  all conditions hold
```
