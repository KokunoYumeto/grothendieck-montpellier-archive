# How the run worked: Q118_04_118_037

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q118_04_118_037

Page: cote 118, scan 37. Written by tools/done.py from out/progress.log, 2026-12-02 19:37:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 1 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 1 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

1 places listed.

| by choice | places |
|---|---|
| mine | 1 |

| decided by | places |
|---|---|
| SKELETON | 1 |

| confidence | places |
|---|---|
| high | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:36:23 UTC  PLACES  places=1 pictures=1 his=0 placed_by_map=4
2026-12-02 19:36:37 UTC  CROP  P02 P02_c01.jpg scan_box=818,322,1128,421 size=700x224
2026-12-02 19:36:50 UTC  READINGS  places=1 letters=2 seen_sha256=a383e55cddd259e87237f84cc83e14acf756aba273a49c6605cda532c69461d4
2026-12-02 19:37:08 UTC  CROP  X01 X01_c01.jpg scan_box=736,544,978,623 size=700x229 on=G01
2026-12-02 19:37:27 UTC  APPLY  places=1 changed=2 page_sha256=0bc8016e774229033a116d5f23f1b774d475ef2935126bd203cd3167ccdc7e1c answers_sha256=44fabdd073a958933c54d78a700cccc717a691ea938ea45cae49d3caeebbee83 unknown_commands=0
2026-12-02 19:37:27 UTC  DONE  all conditions hold
```
