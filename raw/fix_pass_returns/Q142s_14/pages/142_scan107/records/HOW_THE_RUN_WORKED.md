# How the run worked: Q142s_14_142_107

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q142s_14_142_107

Page: cote 142, scan 107. Written by tools/done.py from out/progress.log, 2026-12-02 15:44:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 3 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 2 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

3 places listed.

| by choice | places |
|---|---|
| a letter | 3 |

| decided by | places |
|---|---|
| SKELETON | 3 |

| confidence | places |
|---|---|
| high | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| kept, on a close-up | 2 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:42:20 UTC  PLACES  places=3 pictures=4 his=0 placed_by_map=6
2026-12-02 15:44:09 UTC  CROP  P04 P04_c01.jpg scan_box=1089,1102,1359,1159 size=700x148
2026-12-02 15:44:09 UTC  CROP  P05 P05_c01.jpg scan_box=250,1165,386,1219 size=700x278
2026-12-02 15:44:33 UTC  READINGS  places=3 letters=6 seen_sha256=5c6142e9a3cdd768febc0a1d2d34de272012fee38910db82f37ffc9db8f5b6e3
2026-12-02 15:44:52 UTC  APPLY  places=3 changed=0 page_sha256=fdce8febf1f0f817f63861fcbbd84ee5b7d72e12712384414f13cbc6b5073a91 answers_sha256=65742b074720ccc57f2c9029d2fbcf7d3255a023d699f162d04c1bf0ed2c1c6d unknown_commands=0
2026-12-02 15:44:52 UTC  DONE  all conditions hold
```
