# How the run worked: Q157x5_26_157-5_132

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_26_157-5_132

Page: cote 157-5, scan 132. Written by tools/done.py from out/progress.log, 2026-12-03 15:29:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:27:34 UTC  PLACES  places=6 pictures=2 his=0 placed_by_map=10
2026-12-03 15:27:50 UTC  CROP  P03 P03_c01.jpg scan_box=2458,207,2756,301 size=700x221
2026-12-03 15:27:50 UTC  CROP  P04 P04_c01.jpg scan_box=2343,608,2586,702 size=700x271 on=G02
2026-12-03 15:27:50 UTC  CROP  P05 P05_c01.jpg scan_box=2055,792,2173,863 size=700x421
2026-12-03 15:27:51 UTC  CROP  P06 P06_c01.jpg scan_box=2025,878,2200,938 size=700x240
2026-12-03 15:27:51 UTC  CROP  P09 P09_c01.jpg scan_box=2021,917,2205,987 size=700x266
2026-12-03 15:27:51 UTC  CROP  P10 P10_c01.jpg scan_box=2693,847,2898,918 size=700x242
2026-12-03 15:28:23 UTC  READINGS  places=6 letters=6 seen_sha256=5eef0cea288376634defbdd9a3cb8217e240882c4e268f53cf5fbadd4df56712
2026-12-03 15:29:00 UTC  CROP  X01 X01_c01.jpg scan_box=2707,725,2776,781 size=700x568 on=G02
2026-12-03 15:29:36 UTC  APPLY  places=6 changed=5 page_sha256=320de3727dc7b5a7f5018b4c9d2331db4c4d9132e97947a15fdb42c1d0512c24 answers_sha256=95bef55c1671c26c6fdaf8721739eebde22449df9aebffc624cfed8dc4afd1f9 unknown_commands=0
2026-12-03 15:29:36 UTC  DONE  all conditions hold
```
