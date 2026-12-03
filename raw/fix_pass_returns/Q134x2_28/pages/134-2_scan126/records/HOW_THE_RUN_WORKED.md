# How the run worked: Q134x2_28_134-2_126

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_28_134-2_126

Page: cote 134-2, scan 126. Written by tools/done.py from out/progress.log, 2026-12-03 18:23:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 1 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 3 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

1 places listed.

| by choice | places |
|---|---|
| mine | 1 |

| decided by | places |
|---|---|
| PAGE | 1 |

| confidence | places |
|---|---|
| high | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:21:35 UTC  PLACES  places=1 pictures=13 his=0 placed_by_map=17
2026-12-03 18:22:16 UTC  CROP  P16 P16_c01.jpg scan_box=1393,1947,1485,2001 size=700x411
2026-12-03 18:22:16 UTC  CROP  P06 P06_c01.jpg scan_box=886,705,946,773 size=618x700 on=G06
2026-12-03 18:22:16 UTC  CROP  P07 P07_c01.jpg scan_box=608,813,775,874 size=700x256 on=G07
2026-12-03 18:22:22 UTC  READINGS  places=1 letters=1 seen_sha256=61d2e92c9a813747a28b51905a3669d6cbafc01fcf7670f47a8f36317c289775
2026-12-03 18:23:14 UTC  APPLY  places=1 changed=1 page_sha256=c2d6054df003c8b72bdd90d2f32a70715e8854813af6f83ed0ad4751e4600320 answers_sha256=e981cc37b714ea03103b9a27e475372e4e56689da56d2aec01b9d7273fa41616 unknown_commands=0
2026-12-03 18:23:14 UTC  DONE  all conditions hold
2026-12-03 18:23:38 UTC  DONE  all conditions hold
```
