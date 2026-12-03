# How the run worked: Q157x3_48_157-3_239

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_48_157-3_239

Page: cote 157-3, scan 239. Written by tools/done.py from out/progress.log, 2026-12-03 20:13:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |

| confidence | places |
|---|---|
| high | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:10:18 UTC  PLACES  places=4 pictures=4 his=0 placed_by_map=22
2026-12-03 20:10:27 UTC  CROP  P07 P07_c01.jpg scan_box=595,682,883,781 size=700x241
2026-12-03 20:10:28 UTC  CROP  P07 P07_c02.jpg scan_box=1223,648,1568,747 size=700x201
2026-12-03 20:10:28 UTC  CROP  P08 P08_c01.jpg scan_box=269,775,365,874 size=679x700
2026-12-03 20:10:29 UTC  CROP  P10 P10_c01.jpg scan_box=456,913,992,1055 size=700x185
2026-12-03 20:10:29 UTC  CROP  P10 P10_c02.jpg scan_box=1031,881,1478,1011 size=700x204
2026-12-03 20:10:29 UTC  CROP  P20 P20_c01.jpg scan_box=946,1870,1138,1981 size=700x405
2026-12-03 20:10:39 UTC  READINGS  places=4 letters=4 seen_sha256=e87fca876c857bab4d33de68bdc0088b28a826df5508b61804614cb6c30e460b
2026-12-03 20:10:58 UTC  APPLY  places=4 changed=4 page_sha256=8ed442d8e46760680011abc360fac549ebd96448d5466340e1f086f3dd3d23af answers_sha256=46156ab67e48ce92aa1eff96ea783185a57d463e88d7738baebac827855947fa unknown_commands=0
2026-12-03 20:10:58 UTC  DONE  all conditions hold
2026-12-03 20:13:36 UTC  DONE  all conditions hold
```
