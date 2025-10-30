#!/usr/bin/env python3
"""
Music Downloader CLI - Search YouTube and download as MP3
"""
import sys
import os
import argparse
import inquirer
import yt_dlp


def search_youtube(query, max_results=10):
    """Search YouTube and return a list of results"""
    ydl_opts = {
        'quiet': True,
        'no_warnings': True,
        'extract_flat': True,
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        try:
            # Search using yt-dlp
            search_results = ydl.extract_info(f"ytsearch{max_results}:{query}", download=False)

            if not search_results or 'entries' not in search_results:
                return []

            results = []
            for entry in search_results['entries']:
                if entry:
                    results.append({
                        'title': entry.get('title', 'Unknown'),
                        'url': f"https://www.youtube.com/watch?v={entry['id']}",
                        'duration': entry.get('duration', 0),
                        'uploader': entry.get('uploader', 'Unknown'),
                    })

            return results
        except Exception as e:
            print(f"Error searching YouTube: {e}", file=sys.stderr)
            return []


def format_duration(seconds):
    """Format duration in seconds to MM:SS"""
    if not seconds:
        return "Unknown"
    seconds = int(seconds)  # Convert to int in case it's a float
    mins = seconds // 60
    secs = seconds % 60
    return f"{mins}:{secs:02d}"


def download_as_mp3(url, output_folder):
    """Download YouTube video as MP3"""
    ydl_opts = {
        'format': 'bestaudio/best',
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        }],
        'outtmpl': os.path.join(output_folder, '%(title)s.%(ext)s'),
        'quiet': False,
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            print(f"\nDownloading and converting to MP3...")
            ydl.download([url])
            print(f"✓ Successfully downloaded to {output_folder}")
            return True
    except Exception as e:
        print(f"Error downloading: {e}", file=sys.stderr)
        return False


def main():
    parser = argparse.ArgumentParser(description='Search YouTube and download as MP3')
    parser.add_argument('folder', help='Output folder for downloaded MP3 files')
    args = parser.parse_args()

    # Create output folder if it doesn't exist
    output_folder = os.path.abspath(args.folder)
    os.makedirs(output_folder, exist_ok=True)

    print(f"Output folder: {output_folder}")
    print("Enter search query (or Ctrl+C to exit):")

    try:
        # Read search query from stdin
        query = input("> ").strip()

        if not query:
            print("No query provided", file=sys.stderr)
            sys.exit(1)

        print(f"\nSearching for: {query}")
        results = search_youtube(query)

        if not results:
            print("No results found", file=sys.stderr)
            sys.exit(1)

        # Format choices for inquirer
        choices = []
        for result in results:
            duration = format_duration(result['duration'])
            choice_text = f"{result['title']} - {result['uploader']} ({duration})"
            choices.append((choice_text, result))

        # Interactive selection
        questions = [
            inquirer.List('video',
                         message="Select a video to download",
                         choices=choices,
                         carousel=True)
        ]

        answers = inquirer.prompt(questions)

        if not answers:
            print("\nCancelled", file=sys.stderr)
            sys.exit(1)

        selected = answers['video']
        print(f"\nSelected: {selected['title']}")

        # Download the selected video
        success = download_as_mp3(selected['url'], output_folder)

        if success:
            sys.exit(0)
        else:
            sys.exit(1)

    except KeyboardInterrupt:
        print("\n\nCancelled", file=sys.stderr)
        sys.exit(1)
    except EOFError:
        print("\nNo input provided", file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()
