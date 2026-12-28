# Video & Subtitle Sync Tool (2023)

High school project written from scratch in 2023 without AI. The code is a bit messy, so it is kept here as an archive.

In short, it takes a link via a Tkinter window, downloads and re-encodes the audio, and opens a PyGame window to manually place subtitle timestamps while playing the track (with skip, pause, and undo controls). Then it generates a title/author overlay and renders the final clip using MoviePy and ImageMagick.

### Status
Some dependencies (like `pytube`) are outdated and will not work out of the box anymore.

### Missing files
- Base template video (`.mp4`)
- Custom font file (`.ttf`)
