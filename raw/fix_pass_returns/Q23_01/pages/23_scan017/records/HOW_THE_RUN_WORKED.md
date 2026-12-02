# How the run worked: Q23_01_23_017

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q23_01_23_017

Page: cote 23, scan 17. Written by tools/done.py from out/progress.log, 2026-12-02 13:00:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 5 |
| steps 3 and 4, cut with crop.py | 2 |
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
| PAGE | 2 |
| SKELETON | 1 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:19:08 UTC  PLACES  places=4 pictures=1 his=0 placed_by_map=5
2026-12-02 12:20:05 UTC  CROP  P01 P01_c01.jpg scan_box=761,171,1036,258 size=700x221
2026-12-02 12:20:05 UTC  CROP  P01 P01_c02.jpg scan_box=1114,103,1408,199 size=700x229
2026-12-02 12:20:06 UTC  CROP  P02 P02_c01.jpg scan_box=413,295,514,353 size=700x402
2026-12-02 12:20:06 UTC  CROP  P04 P04_c01.jpg scan_box=1356,309,1477,371 size=700x359
2026-12-02 12:20:06 UTC  CROP  P05 P05_c01.jpg scan_box=703,360,849,446 size=700x412
2026-12-02 12:21:28 UTC  READINGS  places=4 letters=8 seen_sha256=d60be4d868e9fbf89317c22ffcdb2f423d70a4ce6bcb91ef6881d9c4e5474d99
2026-12-02 12:22:03 UTC  CROP  P05 P05_c02.jpg scan_box=840,362,1130,446 size=700x203
2026-12-02 12:22:03 UTC  CROP  X01 X01_c01.jpg scan_box=296,295,369,355 size=700x575 on=G01
2026-12-02 12:23:31 UTC  APPLY  places=4 changed=4 page_sha256=6e3f606c276a635cd313948f7b0cb28e0c07fa0ccb0d80035a7997b0969f3962 answers_sha256=fd84d2828964598b2f2934d86d10d3d085452a40d7f02e377a393b9e48471813 unknown_commands=0
2026-12-02 12:23:31 UTC  DONE  all conditions hold
2026-12-02 13:00:20 UTC  DONE  all conditions hold
```
