import zipfile
import os
import multiprocessing
import threading
import colorama
import webbrowser
import winsound
import base64
import time
from tkinter import filedialog

BLACK = '\u001b[30m'
RED = '\u001b[31m'
GREEN = '\u001b[32m'
YELLOW = '\u001b[33m'
BLUE = '\u001b[34m'
MAGENTA = '\u001b[35m'
CYAN = '\u001b[36m'
WHITE = '\u001b[37m'
RESET = '\u001b[0m'

BOLD = '\u001b[1m'
UNDERLINE = '\u001b[4m'
REVERSE = '\u001b[7m'


class Coloured_text:

    def colour_print(text: str, effect: str) -> None:
        """
        Print `text` using the ANSI sequences to change colour, etc

        :param text: The text to print.
        :param effect: The effect we want.  One of the constants
            defined at the start of this module.
        """
        output_string = "{0}{1}{2}".format(effect, text, RESET)
        print(output_string)

    def _colour(text: str, effect: str) -> None:
        colorama.init()
        Coloured_text.colour_print(text, effect)
        colorama.deinit()


# Sound

soundfolder = "{}\LockedFiles".format(os.getcwd())
beep = r"{}\cb.wav".format(soundfolder)
correct_beep = r"{}\beep.wav".format(soundfolder)

# Active

Active = True
soundnotfound = False

# Play Sound

def process(type):
    if type == "lock":
        pass
    if type == "junlock":
        pass
    if type == "jtoken":
        pass

def shell(cmd):
    if cmd == "?" or cmd == "/":
        print()
        Coloured_text._colour("[LOCK]: Lock a file", BOLD)
        Coloured_text._colour("Usage: 'lock:<filename>'", YELLOW)
        print()
        Coloured_text._colour("[jUNLOCK]: Unlock a file", BOLD)
        Coloured_text._colour("Usage: 'junlock:<filename>' to unlock with password ; 'junlock:<filename>:pwn", YELLOW)
        print()
        Coloured_text._colour("[jTOKEN]: Create a token so that you don't need to enter a password everytime to open the file", BOLD)
        Coloured_text._colour("Usage: 'jtoken:<filename>'", YELLOW)
        print()
        Coloured_text._colour("[actprc]: See the current count of active process", YELLOW)
        Coloured_text._colour("Usage: 'actprc'", BOLD)
    elif cmd.lower() == "credits":
        Coloured_text._colour("Sounds:", CYAN)
        Coloured_text._colour("Correct Beep sound: https://www.fesliyanstudios.com/sound-effects-search.php?q=correct+beep", BOLD)
        Coloured_text._colour("More Info:", BOLD)
        Coloured_text._colour("Title: 5. Camera Beep Sound Effect", YELLOW)
        Coloured_text._colour("Keywords: Tools > Camera Taking Picture", YELLOW)
        Coloured_text._colour("Only sound: http://www.fesliyanstudios.com/soundeffects/2019-02-25/Original/Camera-Longer-Beep-With-Shutter-www.fesliyanstudios.com.mp3", YELLOW)
        print()
        Coloured_text._colour("Beep sound: https://www.soundjay.com/censor-beep-sound-effect.html", BOLD)
        Coloured_text._colour("More Info:", BOLD)
        Coloured_text._colour("Title: Censor Beep 1 Bleep censor sound (0.25s)", YELLOW)
        Coloured_text._colour("Keywords: bleep out, bleeping, censored, censorship", YELLOW)
        Coloured_text._colour("Only sound: https://www.soundjay.com/misc/sounds/censor-beep-01.mp3", YELLOW)
        print()
        print()
        Coloured_text._colour("Coding/Styling", CYAN)
        Coloured_text._colour("Rowexe", BOLD)
        Coloured_text._colour("More Info: ", BOLD)
        Coloured_text._colour("Email: Rowexe7@gmail.com", YELLOW)
    elif cmd.lower() == "actprc":
        Coloured_text._colour("Active Count: {}".format((threading.active_count()+1)), BOLD)
    elif "lock" in cmd.lower():
        process("lock")
    elif "junlock" in cmd.lower():
        process("junlock")
    elif "jtoken" in cmd.lower():
        process("jtoken")
    else:
        Coloured_text._colour("Command not found", YELLOW)

    print()



def kernl():
    global soundnotfound
    if os.path.isfile(beep) == True and os.path.isfile(correct_beep) == True:
        pass
    else:
        soundnotfound = True

def usr():
    global soundnotfound
    while Active == True:
        if soundnotfound == False:
            global path
            dir = os.getcwd()
            for letter in dir:
                path = letter
                break
            userinput = input(r"SHELL @ {} drive  >>> ".format(path))
            shell(userinput)
        else:
            while True:
                Coloured_text._colour("Please unzip the file downloaded and put it in the same directory as this file", YELLOW)
                webbrowser.open_new_tab("http://privserver.epizy.com/LockedFiles.zip")
                ask = input("Press ENTER once done: ")

                if os.path.isdir("LockedFiles") == True:
                    soundnotfound = False
                    continue
                else:
                    Coloured_text._colour("File not found", BOLD)


if __name__ == "__main__":
    multiprocessing.freeze_support()
    mp1 = multiprocessing.Process(target=kernl)
    thread1 = threading.Thread(target=usr)

    mp1.start()
    mp1.join()
    thread1.start()
    thread1.join()