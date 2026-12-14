import os
line = """THE 5-SLOT PRODUCT PHOTO PROMPT
Fill the brackets, paste into any image model:
"[PRODUCT, exact color/material], hero shot on [SURFACE that fits its world],
[ONE prop that proves scale or use], soft window light from the left,
gentle shadow, [BACKGROUND color that contrasts the product], shot on
85mm at f/4, crisp label, no hands, no text, no watermark, square crop."
Example: "amber glass serum bottle, hero shot on wet bathroom stone,
one water droplet rolling off the shoulder, soft window light from
the left, gentle shadow, deep teal background, shot on 85mm at f/4,
crisp label, no hands, no text, no watermark, square crop."
Why it works: surface sells the world, one prop sells the use,
contrast sells the scroll-stop, and the bans kill the usual AI mess."""
os.makedirs("/output", exist_ok=True)
open("/output/entry.txt", "w").write(line + "\n")
print(line)
