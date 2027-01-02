---
name: pulsar-music-gen
description: Turn a link into an MP3 with verified Apple Music credits, square video artwork, embedded lyrics, and timed lyric files.
---

# Pulsar Music Gen

Turn the link into an MP3 that looks and feels official in Apple Music: the right credits, a sharp square cover, and lyrics you can actually see. Ask for the link if it is missing. From a playlist, do only the selected track unless asked for all of them.

Get the video with the `watch` skill.

- **Audio:** the original recording at the best quality available, unchanged unless the user asks.
- **Credits:** title, artist, album, and any other details you can support, for this exact recording. Name the artist the way Apple Music labels them, and show the link you matched. Resolve the real album name; it is never blank or `Unknown Album`. Ask when a credit is missing or the match is unclear. Put the source link in the comment.
- **Cover:** the best-looking frame of the video, taken from the highest-quality source and cropped to a square without upscaling. Aim for at least 1000×1000. Ask for artwork if no frame works.
- **Lyrics:** in the original language, matching the vocals, with each line timed to when it is sung. Embed both plain and timed lyrics in the MP3. Use lyrics the user supplies or is allowed to use, otherwise transcribe them. Mark words you are unsure of. Say so if the track is instrumental, and ask if you can't get reliable lyrics.

Use ID3v2.3 tags so Apple Music can read them.

Save `Artist - Title.mp3` in `~/Downloads/Music/<thread-id>/`, one folder per thread, unless the user picks another place. Beside it, save the lyrics as `.lyrics.txt`, `.lrc`, and `.transcript.json` with timings.

Before you finish, check the saved file itself: it plays through, the credits and cover are right, and the lyrics line up. Then delete your temporary files.

Link the MP3 and lyric files, and give the artist, title, cover size, where the lyrics came from, and how confident you are in the timing. Explain how to paste the lyrics into Apple Music if they don't show. Leave the user's music library alone, and don't claim it works in Apple Music unless you checked there.
