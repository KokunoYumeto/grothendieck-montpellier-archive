# How the run worked: Q157x4_56_157-4_281

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_56_157-4_281

Page: cote 157-4, scan 281. Written by tools/done.py from out/progress.log, 2026-12-03 16:14:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:11:23 UTC  PLACES  places=6 pictures=4 his=0 placed_by_map=10
2026-12-03 16:12:28 UTC  CROP  P01 P01_c01.jpg scan_box=445,93,670,168 size=700x233
2026-12-03 16:12:28 UTC  CROP  P02 P02_c01.jpg scan_box=961,457,1110,562 size=700x493
2026-12-03 16:12:28 UTC  CROP  P02 P02_c02.jpg scan_box=706,462,960,643 size=700x499
2026-12-03 16:12:28 UTC  CROP  P04 P04_c01.jpg scan_box=702,918,1050,1085 size=700x336
2026-12-03 16:12:29 UTC  CROP  P06 P06_c01.jpg scan_box=954,1328,1262,1420 size=700x209
2026-12-03 16:12:29 UTC  CROP  P09 P09_c01.jpg scan_box=587,1933,962,2030 size=700x181
2026-12-03 16:12:29 UTC  CROP  P11 P11_c01.jpg scan_box=59,883,343,1151 size=700x661 on=page.jpg
2026-12-03 16:12:29 UTC  CROP  P11 P11_c02.jpg scan_box=262,684,530,948 size=700x690 on=page.jpg
2026-12-03 16:12:29 UTC  CROP  X01 X01_c01.jpg scan_box=1059,1907,1478,2002 size=700x159 on=G04
2026-12-03 16:13:19 UTC  READINGS  places=6 letters=6 seen_sha256=cfad44e9a36302680a52640ab41e62f3f47d0b33e5e739deb946f62f538729ea
2026-12-03 16:13:48 UTC  CROP  P02 P02_c03.jpg scan_box=786,639,941,697 size=700x262
2026-12-03 16:14:41 UTC  APPLY  places=6 changed=7 page_sha256=cac921e1f375443f00045ed7e213b7b97c21604572b0cc20083dcda9892b8911 answers_sha256=e49d6d3e9c81e26823b58d6f6011bd90fc499754cc3c617d33c3af87c8f7f4ba unknown_commands=0
2026-12-03 16:14:41 UTC  DONE  all conditions hold
```
