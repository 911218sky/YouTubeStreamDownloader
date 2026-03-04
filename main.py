import subprocess
import time
import os
import re
import shutil
import signal

_part_cache: dict[str, tuple[float, list[str]]] = {}
def _env_int(key: str, default: int) -> int:
    try:
        v: str | None = os.environ.get(key)
        return int(v) if v is not None else default
    except Exception:
        return default
INACTIVITY_FINALIZE_SECONDS: int = _env_int("YSDL_INACTIVITY_FINALIZE_SECS", 0)
FINALIZE_TIMEOUT_SECONDS: int = _env_int("YSDL_FINALIZE_TIMEOUT_SECS", 0)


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

def downloaded_size(output_filename: str) -> int:
    try:
        dirname: str = os.path.dirname(output_filename) or "."
        stem: str = os.path.splitext(os.path.basename(output_filename))[0]
        candidates: set[str] = {output_filename, f"{output_filename}.part"}
        total: int = 0
        for p in candidates:
            if os.path.isfile(p):
                total += os.path.getsize(p)
        part_paths: list[str] = []
        try:
            dir_mtime: float = os.stat(dirname).st_mtime
        except Exception:
            dir_mtime = -1.0
        key: str = f"{dirname}|{stem}"
        entry = _part_cache.get(key)
        if entry and entry[0] == dir_mtime:
            part_paths = entry[1]
        else:
            try:
                for d in os.scandir(dirname):
                    if d.is_file():
                        n: str = d.name
                        if n.startswith(stem) and n.endswith(".part"):
                            part_paths.append(d.path)
            except Exception:
                pass
            _part_cache[key] = (dir_mtime, part_paths)
        for p in part_paths:
            if p not in candidates and os.path.isfile(p):
                total += os.path.getsize(p)
        return total
    except Exception:
        return 0


def choose_downloader_args() -> list[str]:
    try:
        if shutil.which("aria2c"):
            return ["--downloader", "aria2c", "--downloader-args", "aria2c:-x16 -s16 -j16 -k1M"]
    except Exception:
        pass
    return []


def wait_for_finalize(process: subprocess.Popen[bytes]) -> None:
    try:
        if FINALIZE_TIMEOUT_SECONDS > 0:
            process.wait(timeout=FINALIZE_TIMEOUT_SECONDS)
        else:
            process.wait()
    except Exception:
        pass

def download_stream(url: str, output_filename: str) -> None:
    """Download a livestream with auto-reconnect."""
    last_data_received: float = time.time()
    last_size: int = downloaded_size(output_filename)
    while True:
        try:
            command: list[str] = [
                "yt-dlp",
                "--live-from-start",
                "--quiet",
                "--no-warnings",
                "--merge-output-format", "mp4",
                "--retries", "3",
                "--fragment-retries", "3",
                "--concurrent-fragments", "6",
                "-f", "bestvideo+bestaudio/best",
                "-o", output_filename,
                url,
            ]
            extra: list[str] = choose_downloader_args()
            if extra:
                command.extend(extra)

            process: subprocess.Popen[bytes] = subprocess.Popen(
                command, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL
            )

            print(f"Downloading -> {output_filename}")

            try:
                while process.poll() is None:
                    time.sleep(1)
                    current_size: int = downloaded_size(output_filename)
                    if current_size > last_size:
                        last_size = current_size
                        last_data_received = time.time()
                    if INACTIVITY_FINALIZE_SECONDS > 0 and time.time() - last_data_received > INACTIVITY_FINALIZE_SECONDS:
                        print("Timeout, waiting for finalization...")
                        try:
                            process.send_signal(signal.SIGINT)
                        except Exception:
                            pass
                        wait_for_finalize(process)
                        if process.poll() is None:
                            print("Finalize timeout, forcing stop")
                            process.terminate()
                        return
            except KeyboardInterrupt:
                print("Interrupted, waiting for finalization...")
                try:
                    process.send_signal(signal.SIGINT)
                except Exception:
                    pass
                wait_for_finalize(process)
                if process.poll() is None:
                    print("Finalize timeout, forcing stop")
                    process.terminate()
                return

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
