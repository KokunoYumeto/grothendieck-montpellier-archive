# How the run worked: Q12s_01_12_022

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q12s_01_12_022

Page: cote 12, scan 22. Written by tools/done.py from out/progress.log, 2026-12-02 16:29:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 2 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 4 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

2 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 1 |
| medium | 1 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 16:00:36 UTC  PLACES  places=2 pictures=3 his=0 placed_by_map=10
2026-12-02 16:02:26 UTC  CROP  P01 P01_c01.jpg scan_box=217,116,297,183 size=700x586
2026-12-02 16:02:26 UTC  CROP  X01 X01_c01.jpg scan_box=1119,666,1394,741 size=700x191 on=G02
2026-12-02 16:02:26 UTC  CROP  P06 P06_c01.jpg scan_box=404,742,1021,1301 size=700x634
2026-12-02 16:02:26 UTC  CROP  P06 P06_c02.jpg scan_box=1009,739,1586,1243 size=700x611
2026-12-02 16:04:26 UTC  READINGS  places=2 letters=3 seen_sha256=8a0e73dbef9a45290e0e2ba317e890d2baeec3eda3215f9a4e85dab81f3403f8
2026-12-02 16:27:57 UTC  APPLY  places=2 changed=1 page_sha256=907b3e0352b77deb3f0f0a02147694508c480d4b9b148524e26d0402dabdcfa9 answers_sha256=89854bb995fdded5e09ee99500cc271237ec7ce965e390b814dc3dbc7423ee22 unknown_commands=1
2026-12-02 16:27:57 UTC  DONE  all conditions hold
2026-12-02 16:29:41 UTC  DONE  all conditions hold
2026-12-02 16:29:42 UTC  DONE  all conditions hold
```
