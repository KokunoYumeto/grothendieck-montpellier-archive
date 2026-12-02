# How the run worked: Q134x2_07_134-2_075

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_07_134-2_075

Page: cote 134-2, scan 75. Written by tools/done.py from out/progress.log, 2026-12-02 19:28:04 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 3 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 3 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

3 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:24:36 UTC  PLACES  places=3 pictures=7 his=0 placed_by_map=19
2026-12-02 19:25:09 UTC  CROP  P04 P04_c01.jpg scan_box=291,772,654,846 size=700x143
2026-12-02 19:25:09 UTC  CROP  P08 P08_c01.jpg scan_box=1079,1310,1301,1381 size=700x224
2026-12-02 19:25:10 UTC  CROP  P19 P19_c01.jpg scan_box=543,1742,654,1787 size=700x284
2026-12-02 19:26:04 UTC  READINGS  places=3 letters=6 seen_sha256=bd549250f7c9d25d3c6576ddd89e9f1f31cff0d9b294bb17b4e6c2cd009b4930
2026-12-02 19:26:48 UTC  CROP  X01 X01_c01.jpg scan_box=1049,364,1278,460 size=700x293 on=page.jpg
2026-12-02 19:28:04 UTC  APPLY  places=3 changed=4 page_sha256=0009ee6b6695efebb5096a23bde6a8a0898a820e383335f7a2ef3b4e7972873a answers_sha256=d50d9d4f54ebbbe4f2949e655df8f906710884fcd2a481c0c95fe6ea033a815c unknown_commands=0
2026-12-02 19:28:04 UTC  DONE  all conditions hold
```
