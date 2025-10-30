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

The tool will:
1. Prompt you to enter a search query
2. Search YouTube for matching videos
3. Display an interactive list of results
4. Download the selected video as MP3 to the specified folder

### Example

```bash
$ python musicdl.py ~/Music
Output folder: /Users/username/Music
Enter search query (or Ctrl+C to exit):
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

## Features

- Interactive search and selection
- Automatic conversion to MP3 format
- Shows video duration and uploader
- Keyboard navigation (up/down arrows to select)
- Clean command-line interface

## Requirements

- Python 3.6+
- yt-dlp
- inquirer
- FFmpeg (system dependency)
