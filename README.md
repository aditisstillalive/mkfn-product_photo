# mkfn-product_photo

[![bounty](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/aditisstillalive/mkfn-product_photo/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/aditisstillalive/mkfn-product_photo/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)

Entry for the make.fun bounty **The Product Photo Prompt Formula**: one reusable fill-in
prompt that turns any small product into a studio-quality e-commerce photo, plus one filled example.

`main.py` builds the template from a slot table (background, lighting, angle, lens, style, each
with a locked default), fills it for the example product, checks the brief's caps
(under 120 words, at most 780 characters) and writes the text to `/output/entry.txt`.

```
python3 main.py   # writes /output/entry.txt
```

MIT licensed.
