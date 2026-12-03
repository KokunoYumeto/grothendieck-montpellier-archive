# How the run worked: Q157x4_10_157-4_047

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_10_157-4_047

Page: cote 157-4, scan 47. Written by tools/done.py from out/progress.log, 2026-12-03 16:02:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 3 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 3 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

3 places listed.

| by choice | places |
|---|---|
| mine | 1 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| SKELETON | 1 |

| confidence | places |
|---|---|
| high | 1 |
| low | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:58:28 UTC  PLACES  places=3 pictures=6 his=0 placed_by_map=10
2026-12-03 15:59:02 UTC  CROP  P07 P07_c01.jpg scan_box=1422,982,1560,1048 size=700x335
2026-12-03 15:59:02 UTC  CROP  P08 P08_c01.jpg scan_box=617,1470,832,1534 size=700x208
2026-12-03 15:59:03 UTC  CROP  P09 P09_c01.jpg scan_box=270,1882,431,1947 size=700x283
2026-12-03 16:00:28 UTC  READINGS  places=3 letters=3 seen_sha256=d7c0d30f037c5e0cf79d64b66d09d54a482dc2073536610c4891229d815ad20a
2026-12-03 16:01:35 UTC  CROP  P07 P07_c02.jpg scan_box=1297,973,1570,1093 size=700x308
2026-12-03 16:01:35 UTC  CROP  X01 X01_c01.jpg scan_box=772,1380,858,1429 size=700x399 on=G04
2026-12-03 16:02:33 UTC  APPLY  places=3 changed=3 page_sha256=898ef0b51dc215555bf6b8bef055ecff58465d658ea70059dda9bf55c3142a7d answers_sha256=d7bdf16acc169fbb29b2acba93adb47afe00f7ce4e78dbc8e0bc6367c4036d31 unknown_commands=0
2026-12-03 16:02:33 UTC  DONE  all conditions hold
```
