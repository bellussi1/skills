---
name: subtitle-pro
description: "Create video subtitles and closed captions with accurate text, comfortable reading time, SRT or VTT format, and a final review. Use when someone asks to subtitle a video, fix automatic captions, or prepare a subtitle file."
metadata:
  tags: "content-and-video accessibility subtitles video-production"
---

# Professional Subtitles

> Adaptation of "subtitle-pro" (credits and license in CREDITS.txt).

## Overview

Subtitles increase reach (audiences in other languages), accessibility (people who are deaf or hard of hearing), and retention, because many people watch short video without sound, as on Reels and TikTok. Subtitling well is a craft: accurate transcription, comfortable reading time, clean formatting, and a standard file (SRT or VTT).

This skill teaches how to create, time, style, and review subtitles.

## When to use

- Subtitling videos for YouTube, courses, or promotion
- Creating captions for accessibility
- Translating a video using a subtitle file
- Fixing automatic captions
- Deciding between burned-in subtitles and a separate file

## How the AI should apply it

When the person pastes the transcript (or the spoken text) and asks for subtitles, ask, if you don't already know: where the video will be posted, whether it's subtitles or closed captions, and whether there is a list of names and technical terms. Then:

1. Break the text into blocks (cues) that follow the timing and line rules below.
2. Deliver in the requested format (SRT by default), with standard numbering and timestamps.
3. If the person didn't provide timings, say the timings need to come from the video and leave the blocks ready to sync.
4. List spelling questions (names, acronyms, terms) for the person to confirm.
5. Finish with the review checklist.

## Core concepts

- **Subtitles vs. closed captions.**
  Subtitles are the transcribed or translated speech. Closed captions also include sound descriptions, like [music] and [laughter], for accessibility. If the goal is accessibility, speech-only subtitles are not enough.
- **Timing rules.**
  Each block stays on screen for at least about 1 second and at most about 7. Comfortable reading for adults is about 20 characters per second (160 to 180 words per minute). The block appears when the speech starts, disappears at a natural pause, and avoids crossing a scene cut awkwardly.
- **Line discipline.**
  At most 2 lines per block, with about 42 characters per line. Break at natural phrase boundaries, never in the middle of an expression. One idea per block, whenever possible.
- **Format basics.**
  SRT: numbered blocks with timestamps in `HH:MM:SS,mmm` format, simple and accepted everywhere. WebVTT: similar to SRT, but with styling and positioning for web players. ASS/SSA: advanced styling (karaoke, positioning), more used for burned-in subtitles.
- **Separate file vs. burned-in.**
  A separate file (SRT or VTT uploaded alongside) can be toggled on and off, helps search, and is what platforms prefer. Burned-in is always visible and necessary in some social feeds, but can't be changed later. The default is a separate file; burn in only where the platform requires it.
- **Automatic captions need a human.**
  Automatic transcription handles much of the work quickly, but errors concentrate in names, technical terms, and similar-sounding words — exactly where accuracy matters most. Always review.

## Step by step

1. **Transcribe accurately.**
   For closed captions, transcribe the speech and put important sounds in brackets. In videos with more than one person, identify who is speaking. Get names and technical terms right: ask the client for a term list.
2. **Time the blocks.**
   Align to the speech, with the subtitle entering slightly early (100 to 200 milliseconds). Split long sentences into several blocks at the pauses. No overlaps and no gaps that make the subtitle flicker.
3. **Format it properly.**
   1 to 2 lines, up to 42 characters per line, correct SRT or VTT syntax. One malformed timestamp can break the whole file. Use UTF-8 encoding for accents and special characters.
4. **Style with intent.**
   For burned-in subtitles: legible font, good size for phones, high contrast (white text with a black outline or shadow works on any background), and placement inside the safe area, away from the buttons and profile elements each platform overlays.
5. **Review.**
   Watch with subtitles only and no sound: can you follow the video? Check sync throughout, spelling, speaker names, overlaps, and block duration.
6. **Deliver the right way.**
   File name by convention (such as `video.en.srt`), sent as a separate file where supported and burned in where required. When translating, translate the meaning, not word by word, respect the timing limits, and ask a native speaker to review.

## Common mistakes

- **Publishing raw automatic captions.**
  "let's check the new calendar" appears where the person said something else. An error in professional content looks like carelessness. Always review.
- **Huge blocks.**
  Four lines flashing for 2 seconds — nobody reads that. Split at the pauses and respect reading speed.
- **Bad line breaks.**
  Splitting a word in half or separating the adjective from the noun across lines. Break at phrase boundaries.
- **Subtitles drifting out of sync.**
  In long videos, subtitles gradually lose sync, often due to frame-rate differences. Check the end, not just the beginning.
- **Text behind the buttons.**
  Burned-in subtitles hidden by the controls or the profile. Know each platform's safe area.
- **Forgetting accessibility.**
  Speech only, no sound descriptions, small low-contrast text. If the goal is accessibility, do full closed captions.

## Practice case

> Caption a two-speaker clip where the second voice interrupts the first.

For a worked example and a failure to check, see [the review notes](references/example.md).
