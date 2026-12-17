---
name: ffmpeg-pro
description: "Write FFmpeg commands to convert, compress, trim, subtitle, extract audio, and batch-process videos. Use when someone wants to make a video smaller, change its format, cut a segment without losing quality, or automate a folder of files."
metadata:
  tags: "content-and-video ffmpeg media-processing video-production"
---

# FFmpeg Pro

> Adaptation of "ffmpeg-pro" (credits and license in CREDITS.txt).

## Overview

FFmpeg is the Swiss army knife of media: conversion, compression, trimming, subtitles, streaming, thumbnails, and GIFs. All from the command line, all free. Professionals use it to process many files at once, which no click-based program does. This skill covers the essential patterns: the options you actually use, quality control, and recipes for the 20 tasks that solve 95% of real work.

How to apply: the person describes what they want (file, format, where it will be used). You write the ready-to-copy command, explain each part in a few lines, and remind them to test on a copy of the file. Replace the file names with theirs.

## When to use

- Converting video and audio between formats and codecs
- Compressing files for the web or messaging apps
- Trimming, joining, or extracting segments without re-encoding
- Burning subtitles into video or extracting subtitle tracks
- Batch-processing files with scripts

## Core concepts

- **The basic structure.** `ffmpeg -i input.mp4 [options] output.mp4`. Options before `-i` apply to the input; options after apply to the output. Order matters: `-ss` before `-i` is fast seeking; after `-i` it is accurate seeking.
- **Codecs: `-c:v` and `-c:a`.** `copy` copies the stream without re-encoding (instant and lossless). `libx264` and `libx265` for video, `aac` for audio. The default AAC bitrate is low: always set `-b:a 192k` or higher.
- **Quality control: CRF.** The Constant Rate Factor: `-crf 23` is the x264 default (lower = better quality and a bigger file). Sweet spots: 18 to 20 (high quality), 21 to 24 (web delivery), 28 or higher (small file, visible loss). One number beats guessing the bitrate in most cases.
- **Presets trade time for size.** `-preset slow` compresses better than `ultrafast` at the same CRF: same quality, smaller file, slower conversion. For a one-off conversion, `medium` or `slow` pays off. For live streaming, `ultrafast`.
- **Filters: `-vf` and `-af`.** Video and audio filter chains: `scale`, `crop`, `fps`, `subtitles`, `loudnorm`, `volume`. Chain with commas: `-vf "scale=1280:-1,subtitles=subtitles.srt"`.
- **Never overwrite by accident.** FFmpeg asks before overwriting. In scripts use `-n` (never overwrite) or `-y` (always). Test on copies: one wrong option can destroy the only copy.

## Practical workflow

**Essential recipes (adapt the file names):**

1. **Compress for the web (H.264):**
   `ffmpeg -i input.mp4 -c:v libx264 -crf 23 -preset medium -c:a aac -b:a 192k -movflags +faststart output.mp4`
   (`faststart` puts the metadata at the start of the file, so it plays on the web before fully downloading.)
2. **Compress even smaller (H.265):**
   `ffmpeg -i input.mp4 -c:v libx265 -crf 26 -preset medium -c:a aac -b:a 160k -tag:v hvc1 output.mp4`
3. **Trim without re-encoding:**
   `ffmpeg -ss 00:01:30 -i input.mp4 -t 00:00:45 -c copy clip.mp4`
4. **Extract the audio:**
   `ffmpeg -i input.mp4 -vn -c:a libmp3lame -b:a 192k audio.mp3`
5. **Convert to GIF (good quality, two-pass palette):**
   `ffmpeg -i input.mp4 -vf "fps=15,scale=480:-1:flags=lanczos,palettegen" palette.png`
   `ffmpeg -i input.mp4 -i palette.png -lavfi "fps=15,scale=480:-1:flags=lanczos[x];[x][1:v]paletteuse" output.gif`
6. **Burn subtitles into the video:**
   `ffmpeg -i input.mp4 -vf "subtitles=subtitles.srt:force_style='FontSize=18'" -c:a copy output.mp4`
7. **Grab a thumbnail (one frame):**
   `ffmpeg -ss 00:00:10 -i input.mp4 -frames:v 1 thumbnail.jpg`
8. **Join files with the same codec:**
   - Write a list file (`file 'a.mp4'` on each line) and run:
   `ffmpeg -f concat -safe 0 -i list.txt -c copy joined.mp4`
9. **Normalize the volume (podcast at -16 LUFS):**
   `ffmpeg -i input.wav -af loudnorm=I=-16:TP=-1.5:LRA=11 output.wav`
10. **Convert a whole folder in batch:**
    `for f in *.mov; do ffmpeg -i "$f" -c:v libx264 -crf 23 -c:a aac -b:a 192k "${f%.mov}.mp4"; done`

## Common mistakes

- **Forgetting the audio bitrate (`-b:a`).** The default AAC bitrate (around 128k or less) can audibly degrade the sound. Always set it.
- **Re-encoding when `copy` would do.** Trimming or changing containers with the default options re-encodes needlessly: slower and lossy. Use `-c copy` when you are not changing the streams.
- **Confusing the position of `-ss`.** Before `-i`: fast, but limited to keyframes (the cut "snaps" to them). After `-i`: frame-accurate, but slower. For precise cuts, put it after.
- **Forgetting `faststart` on the web.** Without `-movflags +faststart`, the MP4 has to download fully before it plays. Always include it for web delivery.
- **Overwriting the originals.** Converting in place, or using `-y` in a loop over the source folder. Write output to another folder, check it, and only then clean up.
- **Ignoring the pixel format.** Some players choke on `yuv444p`, which x264 can produce from certain inputs. Add `-pix_fmt yuv420p` for maximum compatibility.

## Practice case

> Extract a five-second preview starting at second 12 from a video that may lack audio.

For a worked example and a failure to check, see [the review notes](references/example.md).
