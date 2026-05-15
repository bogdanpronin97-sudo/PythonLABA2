import argparse
import random
import subprocess
from pathlib import Path


def run(cmd):
    subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def get_mp3_files(source: Path):
    return list(source.glob("*.mp3"))


def cut_fragment(input_file, output_file, start, duration, fade=False):
    cmd = [
        "ffmpeg", "-y",
        "-ss", str(start),
        "-t", str(duration),
        "-i", str(input_file),
        "-acodec", "mp3",
    ]

    if fade:
        cmd += [
            "-af",
            f"afade=t=in:st=0:d=1,afade=t=out:st={max(0, duration-1)}:d=1"
        ]

    cmd.append(str(output_file))
    run(cmd)


def get_duration(file):
    result = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries",
         "format=duration", "-of",
         "default=noprint_wrappers=1:nokey=1", str(file)],
        capture_output=True,
        text=True
    )
    return float(result.stdout.strip())


def main():
    parser = argparse.ArgumentParser()

    parser.add_argument("--source", "-s", required=True)
    parser.add_argument("--destination", "-d")
    parser.add_argument("--count", "-c", type=int)
    parser.add_argument("--frame", "-f", type=int, default=10)
    parser.add_argument("--log", "-l", action="store_true")
    parser.add_argument("--extended", "-e", action="store_true")

    args = parser.parse_args()

    source = Path(args.source)

    if not source.exists():
        print("Source folder not found")
        return

    files = get_mp3_files(source)

    if not files:
        print("No mp3 files found")
        return

    if args.count:
        files = random.sample(files, min(args.count, len(files)))

    output = args.destination or str(source / "mix.mp3")

    temp_files = []

    for i, file in enumerate(files, 1):

        if args.log:
            print(f"--- processing file {i}: {file.name}")

        duration = get_duration(file)

        frame = args.frame or 10

        if duration <= frame:
            start = 0
        else:
            start = random.randint(0, int(duration - frame))

        temp_out = source / f"temp_{i}.mp3"
        temp_files.append(temp_out)

        cut_fragment(
            file,
            temp_out,
            start,
            frame,
            fade=args.extended
        )

    # concat list
    concat_file = source / "concat.txt"

    with open(concat_file, "w", encoding="utf-8") as f:
        for t in temp_files:
            f.write(f"file '{t.as_posix()}'\n")

    run([
        "ffmpeg", "-y",
        "-f", "concat",
        "-safe", "0",
        "-i", str(concat_file),
        "-acodec", "mp3",
        output
    ])

    # cleanup
    for t in temp_files:
        if t.exists():
            t.unlink()

    if concat_file.exists():
        concat_file.unlink()

    if args.log:
        print("--- done!")


if __name__ == "__main__":
    main()
