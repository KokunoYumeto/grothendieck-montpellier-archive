# How the run worked: Q23_02_23_023

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q23_02_23_023

Page: cote 23, scan 23. Written by tools/done.py from out/progress.log, 2026-12-02 13:08:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 5 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 2 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:09:51 UTC  PLACES  places=4 pictures=1 his=0 placed_by_map=5
2026-12-02 12:10:42 UTC  CROP  P01 P01_c01.jpg scan_box=987,82,1271,183 size=700x249
2026-12-02 12:10:42 UTC  CROP  P02 P02_c01.jpg scan_box=459,173,619,262 size=700x389
2026-12-02 12:10:42 UTC  CROP  P02 P02_c02.jpg scan_box=667,175,869,274 size=700x343
2026-12-02 12:10:43 UTC  CROP  P05 P05_c01.jpg scan_box=464,349,1130,430 size=700x85
2026-12-02 12:10:43 UTC  CROP  P06 P06_c01.jpg scan_box=15,2056,119,2148 size=700x619
2026-12-02 12:11:30 UTC  READINGS  places=4 letters=7 seen_sha256=620e4776963122a40cce5f797eb6f645087c86fec0c96de3310268f1e478cd1f
2026-12-02 12:12:07 UTC  CROP  P06 P06_c02.jpg scan_box=30,797,111,855 size=700x501
2026-12-02 12:13:19 UTC  APPLY  places=4 changed=2 page_sha256=ae07ffa6ba4bf9d609ba9043e52dc2364fbe1803ade2e27acc78c0c441849918 answers_sha256=af5a94f89a21daa4c3653db41c08e9e617385c129081446118b92c1a77f9baa6 unknown_commands=0
2026-12-02 12:13:19 UTC  DONE  all conditions hold
2026-12-02 13:08:48 UTC  DONE  all conditions hold
```
