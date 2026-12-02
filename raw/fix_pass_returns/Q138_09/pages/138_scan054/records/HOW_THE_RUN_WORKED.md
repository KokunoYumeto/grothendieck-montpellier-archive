# How the run worked: Q138_09_138_054

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q138_09_138_054

Page: cote 138, scan 54. Written by tools/done.py from out/progress.log, 2026-12-02 13:52:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 1 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 2 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

1 places listed.

| by choice | places |
|---|---|
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |

| confidence | places |
|---|---|
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:40:27 UTC  PLACES  places=1 pictures=1 his=0 placed_by_map=1
2026-12-02 13:40:53 UTC  CROP  P01 P01_c01.jpg scan_box=190,117,437,218 size=700x286 on=page.jpg
2026-12-02 13:40:53 UTC  CROP  P01 P01_c02.jpg scan_box=255,211,546,360 size=700x358 on=page.jpg
2026-12-02 13:41:21 UTC  READINGS  places=1 letters=2 seen_sha256=e50b47219185c38b55aa73682f4a20519740ae8796c264c242bc5311404d97a7
2026-12-02 13:41:42 UTC  CROP  X01 X01_c01.jpg scan_box=694,587,1133,779 size=700x306 on=page.jpg
2026-12-02 13:42:43 UTC  APPLY  places=1 changed=1 page_sha256=63cd190ae70f13f54f929340f42701484a3858ca7b0697e6c20434e7f191fb36 answers_sha256=fa12f4f4bb510f52eb9eaee8197da0e3f48ca0d2c8a362e81c8f0b8ebc1532b8 unknown_commands=0
2026-12-02 13:42:43 UTC  DONE  all conditions hold
2026-12-02 13:52:32 UTC  DONE  all conditions hold
```
