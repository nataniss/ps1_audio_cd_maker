# PS1 Audio CD Maker

Name is pretty self-explanitory; *PS1 Audio CD Maker* is a *really simple* Python script that converts normal audio files *(.mp3, .m4a, .ogg, .wav, .opus)* into CD-DA *(Compact Disc Digital Audio)* format discs, in the form of **.BIN** and **.CUE** files. From there, they can be played on an emulator or be burned to real discs.

### How?
This script grabs all audio files and converts them to PCM data *(Signed 16-bits PCM, 2 channel (Stereo), 44100 Hz)*; Then it mashes them all up into the final, Red Book CD-DA **.BIN** file. An additional **.CUE** file is created to guide emulators when a track *stops* and when another track *begins*.

### Why?
Vib-Ribbon is a PS1 game that uses CD-DA discs to build custom levels with your own music. As I am a fan of Vib-Ribbon, I made this quick script to create my own levels with my favorite songs! Then, I thought it be nice to share this script in GitHub for others to use. **So, here we are!**

### How to run
You'll need *Python* and *FFMPEG* installed. To install *PS1 Audio CD Maker*, either download the *ps1_audio_cd_maker.py* or clone the whole repository with *git*:
```sh
# Optional
git clone https://github.com/nataniss/ps1_audio_cd_maker/
```
*PS1 Audio CD Maker* converts *individual files* or *whole folders*.
```sh
# Individual file
ps1_audio_cd_maker.py C:\Music\AwesomeSong.mp3

# Whole folder
ps1_audio_cd_maker.py C:\Music\

# Mix of the two
ps1_audio_cd_maker.py C:\Music\AwesomeSong.mp3 D:\Music
```
After telling the converter which files to use, it will quickly tell you which file will be each track.
```
These files will be converted:
 :: MyAwesomeSong.mp3 (Track 1)
 :: AnotherAwesomeSong.mp3 (Track 2)

Continue? (Y/N) > _
```
Type *Y* and the converting process will begin. After everything's done, you will be prompted to *name* your **.BIN** and **.CUE** files.
```
Converting...
 :: MyAwesomeSong.mp3 - Success
 :: AnotherAwesomeSong.mp3 - Success

Conversion complete.
 :: The next step envolves generating the audio binary and an accompanying CUE file.
 :: You should name these files before converting.

What will be the name of the BIN and the CUE file? > _
```
After naming them, the generation will begin, and, after finishing, it will show you the path where the finalized files are in. **After this, your files are ready to be used!**<br> It should work in any emulator that supports **.BIN**/**.CUE** and **Disk Swapping**.