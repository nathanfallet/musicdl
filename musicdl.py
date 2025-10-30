#!/usr/bin/env python3
"""
Music Downloader CLI - Search YouTube and download as MP3
"""
import sys
import os
import argparse
import re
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


def is_youtube_url(text):
    """Check if text is a YouTube URL (video or playlist)"""
    youtube_regex = re.compile(
        r'(https?://)?(www\.)?(youtube\.com|youtu\.be)/.+'
    )
    return bool(youtube_regex.match(text))


def has_playlist_param(url):
    """Check if URL has a playlist parameter"""
    return 'list=' in url


def has_video_param(url):
    """Check if URL has a video parameter"""
    return 'watch?v=' in url or '&v=' in url


def is_playlist_url(url):
    """Check if URL is a YouTube playlist (and not just a video in a playlist)"""
    return has_playlist_param(url) and not has_video_param(url)


def get_video_info(url):
    """Get information about a single YouTube video"""
    ydl_opts = {
        'quiet': True,
        'no_warnings': True,
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        try:
            info = ydl.extract_info(url, download=False)
            return {
                'title': info.get('title', 'Unknown'),
                'url': url,
                'duration': info.get('duration', 0),
                'uploader': info.get('uploader', 'Unknown'),
            }
        except Exception as e:
            print(f"Error getting video info: {e}", file=sys.stderr)
            return None


def get_playlist_info(url):
    """Get playlist information including title and videos"""
    ydl_opts = {
        'quiet': False,
        'no_warnings': False,
        'extract_flat': 'in_playlist',
        'ignoreerrors': True,
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        try:
            playlist_info = ydl.extract_info(url, download=False)

            if not playlist_info:
                print("Could not fetch playlist information", file=sys.stderr)
                return None

            if 'entries' not in playlist_info:
                print("No entries found in playlist", file=sys.stderr)
                return None

            videos = []
            for entry in playlist_info['entries']:
                if entry and entry.get('id'):
                    videos.append({
                        'title': entry.get('title', 'Unknown'),
                        'url': f"https://www.youtube.com/watch?v={entry['id']}",
                        'duration': entry.get('duration', 0),
                        'uploader': entry.get('uploader', 'Unknown'),
                    })

            return {
                'title': playlist_info.get('title', 'Unknown Playlist'),
                'videos': videos,
                'count': len(videos)
            }
        except Exception as e:
            print(f"Error getting playlist: {e}", file=sys.stderr)
            return None


def format_duration(seconds):
    """Format duration in seconds to MM:SS"""
    if not seconds:
        return "Unknown"
    seconds = int(seconds)  # Convert to int in case it's a float
    mins = seconds // 60
    secs = seconds % 60
    return f"{mins}:{secs:02d}"


def sanitize_filename(name):
    """Sanitize a string to be used as a folder/file name"""
    # Remove or replace invalid characters
    invalid_chars = '<>:"/\\|?*'
    for char in invalid_chars:
        name = name.replace(char, '_')
    return name.strip()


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


def download_playlist(playlist_url, output_folder):
    """Download entire playlist as MP3 files in a dedicated subfolder"""
    # Get playlist info
    print("\nFetching playlist information...")
    playlist_info = get_playlist_info(playlist_url)

    if not playlist_info:
        print("Could not fetch playlist information", file=sys.stderr)
        return False

    playlist_title = sanitize_filename(playlist_info['title'])
    videos = playlist_info['videos']

    if not videos:
        print("No videos found in playlist", file=sys.stderr)
        return False

    # Create subfolder for playlist
    playlist_folder = os.path.join(output_folder, playlist_title)
    os.makedirs(playlist_folder, exist_ok=True)

    print(f"\nPlaylist: {playlist_info['title']}")
    print(f"Videos: {playlist_info['count']}")
    print(f"Downloading to: {playlist_folder}\n")

    # Download all videos
    success_count = 0
    failed_count = 0

    for i, video in enumerate(videos, 1):
        print(f"\n[{i}/{len(videos)}] {video['title']}")

        ydl_opts = {
            'format': 'bestaudio/best',
            'postprocessors': [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '192',
            }],
            'outtmpl': os.path.join(playlist_folder, '%(title)s.%(ext)s'),
            'quiet': False,
            'ignoreerrors': True,
        }

        try:
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                ydl.download([video['url']])
                success_count += 1
                print(f"✓ Downloaded successfully")
        except Exception as e:
            print(f"✗ Error downloading: {e}", file=sys.stderr)
            failed_count += 1

    # Summary
    print(f"\n{'='*60}")
    print(f"Download Complete!")
    print(f"Successfully downloaded: {success_count}/{len(videos)}")
    if failed_count > 0:
        print(f"Failed: {failed_count}")
    print(f"Location: {playlist_folder}")
    print(f"{'='*60}")

    return success_count > 0


def main():
    parser = argparse.ArgumentParser(description='Search YouTube and download as MP3')
    parser.add_argument('folder', help='Output folder for downloaded MP3 files')
    args = parser.parse_args()

    # Create output folder if it doesn't exist
    output_folder = os.path.abspath(args.folder)
    os.makedirs(output_folder, exist_ok=True)

    print(f"Output folder: {output_folder}")
    print("Enter search query or YouTube URL (or Ctrl+C to exit):")

    try:
        # Read input from stdin
        query = input("> ").strip()

        if not query:
            print("No query provided", file=sys.stderr)
            sys.exit(1)

        # Check if input is a YouTube URL
        if is_youtube_url(query):
            # Check if URL has both video and playlist parameters
            if has_video_param(query) and has_playlist_param(query):
                # Ask user what they want to do
                print(f"\nDetected URL with both video and playlist.")
                choice_questions = [
                    inquirer.List('choice',
                                 message="What would you like to download?",
                                 choices=[
                                     ('Just this video', 'video'),
                                     ('Browse the playlist', 'playlist')
                                 ])
                ]

                choice_answer = inquirer.prompt(choice_questions)

                if not choice_answer:
                    print("\nCancelled", file=sys.stderr)
                    sys.exit(1)

                if choice_answer['choice'] == 'playlist':
                    # Download entire playlist
                    success = download_playlist(query, output_folder)
                    sys.exit(0 if success else 1)
                else:
                    # Handle as single video
                    print(f"\nFetching video info...")
                    video_info = get_video_info(query)

                    if not video_info:
                        print("Could not get video information", file=sys.stderr)
                        sys.exit(1)

                    selected = video_info
                    duration = format_duration(selected['duration'])
                    print(f"Video: {selected['title']} - {selected['uploader']} ({duration})")

            elif is_playlist_url(query):
                # Download entire playlist
                success = download_playlist(query, output_folder)
                sys.exit(0 if success else 1)
            else:
                # Handle single video URL
                print(f"\nDetected video URL. Fetching info...")
                video_info = get_video_info(query)

                if not video_info:
                    print("Could not get video information", file=sys.stderr)
                    sys.exit(1)

                selected = video_info
                duration = format_duration(selected['duration'])
                print(f"Video: {selected['title']} - {selected['uploader']} ({duration})")
        else:
            # Handle search query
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
