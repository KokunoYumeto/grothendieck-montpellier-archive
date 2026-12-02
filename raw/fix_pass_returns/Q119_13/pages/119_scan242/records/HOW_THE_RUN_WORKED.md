# How the run worked: Q119_13_119_242

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q119_13_119_242

Page: cote 119, scan 242. Written by tools/done.py from out/progress.log, 2026-12-02 19:22:23 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 3 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:09:08 UTC  PLACES  places=6 pictures=5 his=0 placed_by_map=7
2026-12-02 19:16:04 UTC  CROP  P01 P01_c01.jpg scan_box=1148,290,1420,349 size=700x152
2026-12-02 19:16:05 UTC  CROP  P02 P02_c01.jpg scan_box=335,445,410,519 size=700x691
2026-12-02 19:16:05 UTC  CROP  P03 P03_c01.jpg scan_box=410,447,690,520 size=700x182
2026-12-02 19:16:06 UTC  CROP  X01 X01_c01.jpg scan_box=421,611,541,692 size=700x472 on=G03
2026-12-02 19:16:06 UTC  CROP  P06 P06_c01.jpg scan_box=472,1141,663,1199 size=700x213
2026-12-02 19:16:07 UTC  CROP  P07 P07_c01.jpg scan_box=1370,1188,1495,1243 size=700x308
2026-12-02 19:17:47 UTC  READINGS  places=6 letters=11 seen_sha256=7ae37e1a6df83769657b1898a01e5e473ecd61f96e92b945518b3d60ba35a6d8
2026-12-02 19:19:33 UTC  CROP  P06 P06_c02.jpg scan_box=541,1145,759,1195 size=700x161
2026-12-02 19:21:41 UTC  APPLY  places=6 changed=2 page_sha256=450b7da772f219fa1969b20cac89d6fabdae320cf45ba41d8a71a365ff41b51a answers_sha256=1ce6d2d5b157e4bb5672b1c2a721b7fff6e3a70c5b9ee9ce9f394dcdb97df34a unknown_commands=0
2026-12-02 19:21:41 UTC  DONE  all conditions hold
2026-12-02 19:22:23 UTC  DONE  all conditions hold
```
