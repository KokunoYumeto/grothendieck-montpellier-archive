# How the run worked: Q63sm_06_63_033

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q63sm_06_63_033

Page: cote 63, scan 33. Written by tools/done.py from out/progress.log, 2026-12-02 15:44:47 UTC.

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
| a letter | 2 |
| mine | 1 |

| decided by | places |
|---|---|
| SENSE | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:42:04 UTC  PLACES  places=3 pictures=5 his=0 placed_by_map=21
2026-12-02 15:42:43 UTC  CROP  P07 P07_c01.jpg scan_box=956,727,1118,802 size=700x324
2026-12-02 15:42:44 UTC  CROP  P08 P08_c01.jpg scan_box=1135,724,1331,801 size=700x275
2026-12-02 15:42:44 UTC  CROP  X01 X01_c01.jpg scan_box=1158,794,1356,844 size=700x177 on=G02
2026-12-02 15:43:28 UTC  READINGS  places=3 letters=5 seen_sha256=a39b256c4e602e20060b9743989a076217d47623428601b3325bde665accd6f4
2026-12-02 15:43:54 UTC  CROP  P04 P04_c01.jpg scan_box=1026,337,1209,388 size=700x195
2026-12-02 15:44:47 UTC  APPLY  places=3 changed=1 page_sha256=5201e8e044a7a08decc0f6b9b64c17c94298f27f77eda5da45dfc055033b34d3 answers_sha256=5573b545455eb9fef60d132b76a041ff91ed48d01688d5d7e9802924d0598795 unknown_commands=0
2026-12-02 15:44:47 UTC  DONE  all conditions hold
```
