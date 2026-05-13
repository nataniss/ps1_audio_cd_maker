import sys
from pathlib import Path
import shutil
import subprocess
import wave

# PS1 Audio CD Maker

def make_cdda_binary(output_bin_path, wav_file_path):
    wav_folder = Path(wav_file_path)

    with output_bin_path.open(mode='wb') as f:
        for wav_path in sorted(wav_folder.glob("*.wav")):
            with wave.open(str(wav_path), 'rb') as wf:
                frames = wf.readframes(wf.getnframes())
                f.write(frames)
                print(f" :: Successfully added {wav_path.stem.replace('track', 'Track ')}")

    print(f"\nCD-DA binary file created at {output_bin_path.absolute()}")


def make_cue(parent, temp, name):
    directory = Path(temp)

    total_duration = 0
    durations = []

    for wav_file in sorted(directory.glob('*.wav')):
        with wave.open(str(wav_file), 'rb') as f:
            frames = f.getnframes()
            rate = f.getframerate()

            duration = round(frames / float(rate))
            total_duration = total_duration + duration
            durations.append(total_duration)

    cue_content = f"FILE \"{name}.bin\" BINARY"

    for index, track in enumerate(durations):
        if index < 10:
            track_index = "0" + str(index+1)
        else:
            track_index = str(index+1)
        cue_content += f"\n TRACK {track_index} AUDIO"
        if index == 0:
            cue_content += f"\n  INDEX 01 00:00:00"
        else:
            cue_content += f"\n  INDEX 01 {seconds_to_cue_time(durations[index-1])}"

    cue_path = parent / f"{name}.cue"
    cue_path.write_text(cue_content)

def seconds_to_cue_time(seconds):
    minutes = int(seconds // 60)
    seconds = int(seconds % 60)
    frames = 0
    return f"{minutes:02}:{seconds:02}:{frames:02}"

def convert(paths, script_folder):
    script_folder.mkdir(exist_ok=True)

    name_paths = [str(p.name) for p in paths]

    full_paths = [str(p.resolve()) for p in paths]

    for index, fruit in enumerate(full_paths):
        print(f" :: {name_paths[index]} - Converting", end="", flush=True)
        try:
            subprocess.run(["ffmpeg", "-i", str(full_paths[index]), "-af", "aresample=44100", "-c:a", "pcm_s16le", "-ac", "2", str(script_folder / ("track" + str((index+1)) + ".wav"))], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True) 
            print(f"\r :: {name_paths[index]} - Success    ")
        except subprocess.CalledProcessError as e:
            print(f"\r :: {name_paths[index]} - Failed ({e.returncode})     ")
            continue
        except FileNotFoundError:
            print(f"\r :: {name_paths[index]} - Failed       ")
            print("\nFFMPEG is not installed on your device!\nPlease install FFMPEG before using this tool.")
            return


def ask_to_continue(question):
    while True:
        reply = input(f"{question} (Y/N) > ").lower()

        if reply == 'y':
            return True
        else:
            return False

def run_dir_scan(folder):
    folder_path = Path(folder)

    extensions = {".mp3", ".wav", ".flac", ".ogg", ".m4a", ".opus"}

    return [
        f for f in folder_path.rglob("*")
        if f.suffix.lower() in extensions
    ]

def main():
    if len(sys.argv) == 1:
        print("\nPlease specify the files or folders you want to convert using command line arguments.")
        print("PS1 Audio CD Maker supports:\n :: converting individual files\n :: all audio files inside a folder")
        return

    script_dir = Path(__file__).parent
    script_folder = script_dir / ".ps1_audio_cd_maker"

    if script_folder.exists() and script_folder.is_dir():
        shutil.rmtree(script_folder)
    
    paths_to_convert = []

    print("Checking...")

    for arg in sys.argv[1:]:
        path = Path(arg)
        if path.exists():
            if path.is_file():
                paths_to_convert.append(path)
            elif path.is_dir():
                paths_to_convert.extend(run_dir_scan(arg))
        else:
            print(f" :: {arg} - Not an existing path nor an existing file")

    if paths_to_convert:
        print("\nThese files will be converted:")
        for track, path in enumerate(paths_to_convert):
            print(f" :: {path.name} (Track {track + 1})")

        if ask_to_continue("\nContinue?") == True:
            print("\nConverting...")
            convert(paths_to_convert, script_folder)

            print("\nConversion complete.")
            print(" :: The next step envolves generating the audio binary and an accompanying CUE file.")
            print(" :: You should name these files before converting.")
            bin_name = str(input(f"\nWhat will be the name of the BIN and the CUE file? > "))

            print("\nCreating CUE file...")
            

            make_cue(script_dir, script_folder, bin_name)

            print("CUE creation complete.")
            print("\nCreating BIN file...")

            make_cdda_binary(script_dir / f"{bin_name}.bin", script_folder)

            print(f"\n :: Success! A CD binary file and an accompanying CUE file have been succesfully created.\n :: Saved in parent directory ({script_dir}) as {bin_name}.bin and {bin_name}.cue.\n :: Go play it on Vib-Ribbon now!")
            if script_folder.exists() and script_folder.is_dir():
                shutil.rmtree(script_folder)
    else:
        print("\nNo valid files have been given to the converter.\n\nAborting.")
        return
    

if __name__ == "__main__":
    main()