# ffmpeg-pro — worked example

## Request

Extract a five-second preview starting at second 12 from a video that may lack audio.

## Expected approach

Run ffmpeg -n -ss 12 -i input.mp4 -t 5 -map 0:v:0 -map '0:a:0?' -c:v libx264 -c:a aac preview.mp4 with an available encoder. Check duration and streams with ffprobe.

## Failure to catch

Keep the original and refuse to overwrite an existing preview.
