---
name: pulsar-select-image
description: Start a local server, provide direct links, and capture screenshots of every selected UI change or feature.
---

# Pulsar Select Image

Start a local server, link the user exactly to each selected change, and take an image of each one that is UI. Use the changes selected in the conversation, and ask only if that is unclear. Leave the server running for review.

Each change gets a short label, a working localhost link straight to it, and its screenshot. If a state can't be linked directly, give the nearest link and the steps to reach it. Never invent a link.

Put a red circle on each screenshot around where the user should look, without covering the change. Look at every image to make sure the circle is in the right place and the change is clear. Skip images for changes that aren't UI, and say which ones you couldn't capture.

Save the images as PNGs outside the repo and never commit them. Preserve source and uncommitted work. Do not implement fixes.
