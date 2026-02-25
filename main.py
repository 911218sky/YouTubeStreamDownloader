import subprocess
import time
import os
import re


def get_title(url: str) -> str:
    """Fetch video title using yt-dlp."""
    try:
        result: subprocess.CompletedProcess[str] = subprocess.run(
            ["yt-dlp", "--print", "title", "--no-warnings", url],
            capture_output=True, text=True, timeout=30,
        )
        if result.returncode == 0 and result.stdout.strip():
            title: str = re.sub(r'[\\/*?:"<>|]', "", result.stdout.strip())
            return title
    except Exception:
        pass
    return ""


def download_stream(url: str, output_filename: str) -> None:
    """Download a livestream with auto-reconnect."""
    last_data_received: float = time.time()
    while True:
        try:
            command: list[str] = [
                "yt-dlp",
                "--live-from-start",
                "--quiet",
                "--no-warnings",
                "-f", "bestvideo+bestaudio/best",
                "-o", output_filename,
                url,
            ]

            process: subprocess.Popen[bytes] = subprocess.Popen(
                command, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL
            )

            print(f"Downloading -> {output_filename}")

            while process.poll() is None:
                time.sleep(1)
                if time.time() - last_data_received > 120:
                    print("Timeout, stopping download")
                    process.terminate()
                    return
                last_data_received = time.time()

            if process.returncode == 0:
                print("Download complete")
                break

            print("Interrupted, reconnecting...")

        except Exception as e:
            print(f"Error: {e}")
            time.sleep(10)

if __name__ == "__main__":
    default_dir: str = os.path.join("Downloads")

    while True:
        url: str = input("Enter YouTube live URL (q to quit): ").strip()
        if url.lower() == "q":
            break

        print("Fetching video title...")
        title: str = get_title(url)

        if title:
            filename: str = f"{title}.mp4"
            print(f"Title: {title}")
        else:
            filename = "stream.mp4"
            print("Could not fetch title, using default filename")

        custom: str = input(f"Filename (Enter to use \"{filename}\"): ").strip()
        if custom:
            filename = custom if custom.endswith(".mp4") else f"{custom}.mp4"

        output: str = os.path.join(default_dir, filename)
        os.makedirs(os.path.dirname(output), exist_ok=True)
        download_stream(url, output)
        print("---")
        