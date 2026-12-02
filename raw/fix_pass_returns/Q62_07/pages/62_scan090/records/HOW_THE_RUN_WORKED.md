# How the run worked: Q62_07_62_090

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q62_07_62_090

Page: cote 62, scan 90. Written by tools/done.py from out/progress.log, 2026-12-02 13:32:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 2 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:25:41 UTC  PLACES  places=4 pictures=4 his=0 placed_by_map=10
2026-12-02 13:26:50 UTC  CROP  P02 P02_c01.jpg scan_box=665,194,829,307 size=700x482
2026-12-02 13:26:50 UTC  CROP  P04 P04_c01.jpg scan_box=1105,465,1352,563 size=700x278
2026-12-02 13:26:50 UTC  CROP  P08 P08_c01.jpg scan_box=895,718,1065,861 size=700x589
2026-12-02 13:26:50 UTC  CROP  P08 P08_c02.jpg scan_box=1132,728,1285,888 size=669x700
2026-12-02 13:26:51 UTC  CROP  P09 P09_c01.jpg scan_box=584,879,812,1086 size=700x636
2026-12-02 13:26:51 UTC  CROP  P09 P09_c02.jpg scan_box=603,1098,855,1224 size=700x350
2026-12-02 13:26:51 UTC  CROP  P09 P09_c03.jpg scan_box=357,931,444,1032 size=603x700 on=G02
2026-12-02 13:27:21 UTC  READINGS  places=4 letters=8 seen_sha256=0dfdfc72a3a373cf98de5bf5d98789260203a0a216edbbd0f8744369139ae65e
2026-12-02 13:28:20 UTC  CROP  P09 P09_c04.jpg scan_box=1102,1120,1205,1195 size=700x510
2026-12-02 13:29:34 UTC  APPLY  places=4 changed=2 page_sha256=b9063bcd1fdafd5bc1ad53209b4f903825cbddbaf9483b9081ac1fc18a0c4840 answers_sha256=df8a156cd6234d91819db125edf016061a229c32745db3aaa85d8be1abc3c01b unknown_commands=0
2026-12-02 13:29:34 UTC  DONE  all conditions hold
2026-12-02 13:32:35 UTC  DONE  all conditions hold
```
