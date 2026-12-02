# How the run worked: Q119_13_119_161

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q119_13_119_161

Page: cote 119, scan 161. Written by tools/done.py from out/progress.log, 2026-12-02 19:22:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| SKELETON | 6 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 5 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 18:49:41 UTC  PLACES  places=9 pictures=3 his=0 placed_by_map=10
2026-12-02 18:50:20 UTC  CROP  P02 P02_c01.jpg scan_box=429,159,734,235 size=700x174
2026-12-02 18:50:21 UTC  CROP  P03 P03_c01.jpg scan_box=1141,167,1426,249 size=700x201
2026-12-02 18:50:22 UTC  CROP  P04 P04_c01.jpg scan_box=652,242,784,326 size=700x445
2026-12-02 18:50:23 UTC  CROP  P05 P05_c01.jpg scan_box=1064,245,1387,337 size=700x199
2026-12-02 18:50:25 UTC  CROP  P06 P06_c01.jpg scan_box=999,351,1081,425 size=700x632
2026-12-02 18:50:26 UTC  CROP  P07 P07_c01.jpg scan_box=691,450,821,545 size=700x512
2026-12-02 18:50:27 UTC  CROP  P08 P08_c01.jpg scan_box=198,531,292,615 size=700x626
2026-12-02 18:50:28 UTC  CROP  P09 P09_c01.jpg scan_box=515,1079,870,1170 size=700x179
2026-12-02 18:51:21 UTC  READINGS  places=9 letters=17 seen_sha256=6a425c7764a99cda5b5e907225c59dec72a829efda5a707ec9f78b7d44e1fe56
2026-12-02 18:51:57 UTC  CROP  X01 X01_c01.jpg scan_box=1076,82,1207,154 size=700x385 on=G01
2026-12-02 18:52:33 UTC  CROP  X02 X02_c01.jpg scan_box=88,962,220,1087 size=700x663 on=page.jpg
2026-12-02 18:53:21 UTC  APPLY  places=9 changed=4 page_sha256=4dfcb319864b24e726770bdec3f240a845be996758859f46a5cf390fc0b6cc72 answers_sha256=471714a1ed56b971a953ab6768d8f7253badd9c7f25b15badd3423cfd2109758 unknown_commands=0
2026-12-02 18:53:21 UTC  DONE  all conditions hold
2026-12-02 18:54:47 UTC  DONE  all conditions hold
2026-12-02 19:22:22 UTC  DONE  all conditions hold
```
