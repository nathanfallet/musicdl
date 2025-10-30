# MusicDL - YouTube Music Downloader CLI

A simple command-line tool to search YouTube videos and download them as MP3 files.

## Installation

1. Create and activate a virtual environment:
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. Install Python dependencies:
```bash
pip install -r requirements.txt
```

3. Install FFmpeg (required for audio conversion):
```bash
# macOS
brew install ffmpeg

# Ubuntu/Debian
sudo apt install ffmpeg

# Windows
# Download from https://ffmpeg.org/download.html
```

## Usage

Make sure the virtual environment is activated:
```bash
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

Then run:
```bash
python musicdl.py <output_folder>
```

The tool supports three input modes:
1. **Search query**: Enter any text to search YouTube and select from results
2. **Direct video URL**: Paste a YouTube video URL to download it directly
3. **Playlist URL**: Paste a YouTube playlist URL to download all videos in a dedicated subfolder

### Examples

#### Search by query
```bash
$ python musicdl.py ~/Music
Output folder: /Users/username/Music
Enter search query or YouTube URL (or Ctrl+C to exit):
> never gonna give you up

Searching for: never gonna give you up
? Select a video to download
  ❯ Rick Astley - Never Gonna Give You Up (Official Video) - Rick Astley (3:33)
    Never Gonna Give You Up - Rick Astley (Lyrics) - Music Lyrics (3:12)
    ...

Selected: Rick Astley - Never Gonna Give You Up (Official Video)

Downloading and converting to MP3...
✓ Successfully downloaded to /Users/username/Music
```

#### Direct video URL
```bash
$ python musicdl.py ~/Music
Output folder: /Users/username/Music
Enter search query or YouTube URL (or Ctrl+C to exit):
> https://www.youtube.com/watch?v=dQw4w9WgXcQ

Detected video URL. Fetching info...
Video: Rick Astley - Never Gonna Give You Up (Official Video) - Rick Astley (3:33)

Selected: Rick Astley - Never Gonna Give You Up (Official Video)

Downloading and converting to MP3...
✓ Successfully downloaded to /Users/username/Music
```

#### Playlist URL
```bash
$ python musicdl.py ~/Music
Output folder: /Users/username/Music
Enter search query or YouTube URL (or Ctrl+C to exit):
> https://www.youtube.com/playlist?list=PLx0sYbCqOb8TBPRdmBHs5Iftvv9TPboYG

Fetching playlist information...

Playlist: My Awesome Playlist
Videos: 25
Downloading to: /Users/username/Music/My Awesome Playlist

[1/25] Song 1 - Artist 1
Downloading and converting to MP3...
✓ Downloaded successfully

[2/25] Song 2 - Artist 2
Downloading and converting to MP3...
✓ Downloaded successfully

...

============================================================
Download Complete!
Successfully downloaded: 25/25
Location: /Users/username/Music/My Awesome Playlist
============================================================
```

#### Mixed URL (video from a playlist)
```bash
$ python musicdl.py ~/Music
Output folder: /Users/username/Music
Enter search query or YouTube URL (or Ctrl+C to exit):
> https://www.youtube.com/watch?v=dQw4w9WgXcQ&list=PLx0sYbCqOb8TBPRdmBHs5Iftvv9TPboYG

Detected URL with both video and playlist.
? What would you like to download?
  ❯ Just this video
    Browse the playlist

# If you select "Just this video":
Selected: Rick Astley - Never Gonna Give You Up
Downloading and converting to MP3...
✓ Successfully downloaded to /Users/username/Music

# If you select "Browse the playlist":
Fetching playlist information...
Playlist: My Awesome Playlist
Videos: 25
Downloading to: /Users/username/Music/My Awesome Playlist
[Downloads entire playlist...]
```

## Features

- **Multiple input modes**: Search queries, direct video URLs, or playlist URLs
- **Playlist download**: Automatically downloads entire playlists into organized subfolders
- **Smart URL detection**: Handles mixed URLs (video+playlist) with interactive choice
- **Automatic MP3 conversion**: Downloads and converts to MP3 format automatically
- **Progress tracking**: Shows download progress for each video in playlists
- **Error handling**: Continues downloading even if some videos fail
- **Organized output**: Creates subfolders named after playlists
- **Detailed metadata**: Shows video title, duration, and uploader
- **Clean CLI interface**: Simple and intuitive command-line experience

## Requirements

- Python 3.6+
- yt-dlp
- inquirer
- FFmpeg (system dependency)
