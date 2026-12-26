import threading
import colorama
import os
import zipfile
import webbrowser
import time
import pickle
import base64
import winsound
from tkinter import filedialog


# Some ANSI escape sequences for colours and effects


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

    def colour(text: str, effect: str) -> None:
        colorama.init()
        Coloured_text.colour_print(text, effect)
        colorama.deinit()

# COLOUR

Password_file = "EJ458"
Password_file_extension = "pwn"

# Extensions

Status = True

#sounds

sounddir = r"{}\LockedFiles".format(os.getcwd())
beep = r"{}\cb.wav".format(sounddir)
correct_beep = r"{}\beep.wav".format(sounddir)

#Active

active = True

def locked(password: str, saveas: str, allfiles: list):
    """
    Lock the files!
    :param password: The password defined by the user
    :param alllist: The whole list of files selected
    :param saveas: What should the file be saved as?
    :return:
    """
    files = []


    myzip = zipfile.ZipFile('{}.zip'.format(saveas), mode='w', compression=zipfile.ZIP_DEFLATED)
    for each in allfiles:
        if os.path.isfile(each) == True:
            myzip.write(each)
        else:
            continue

    password_storage = open("EJ458.pwn", "wb")
    encode = base64.b64encode(password.encode())
    pickle.dump(encode, password_storage)
    password_storage.flush()
    password_storage.close()

    try:
        myzip.write("{}.{}".format(Password_file, Password_file_extension))
        myzip.close()
        os.rename("{}.zip".format(saveas), "{}.locked".format(saveas))
        os.remove("{}.{}".format(Password_file, Password_file_extension))
    except Exception:
        Coloured_text.colour("ERROR: Unable to create file", CYAN)
        os.remove("{}.zip".format(saveas))
        os.remove("{}.{}".format(Password_file, Password_file_extension))



def unlocked(password: str, savedas: str, pwn: bool):
    """
    Unlock the files
    :param password: Password entered by the user
    :param savedas: Where is the locked file?
    :param pwn: Is a pwn entered?
    :return:
    """
    try:
        if pwn == True:
            os.rename("{}.locked".format(savedas), "{}.zip".format(savedas))
            pwnextraction = zipfile.ZipFile("{}.zip".format(savedas), mode='r', compression=zipfile.ZIP_DEFLATED)
            pwnextraction.extract("{}.{}".format(Password_file, Password_file_extension))
            pwnextraction.close()
            os.rename("{}.zip".format(savedas), "{}.locked".format(savedas))
            Dummy_password = open("{}.{}".format(Password_file, Password_file_extension), "rb")
            File_password = pickle.load(Dummy_password)
            Dummy_password.close()
            os.remove("{}.{}".format(Password_file, Password_file_extension))
            decoded_password = base64.b64decode(File_password)
            decoded_password = decoded_password.decode()
            decoded = base64.b64decode(password)
            decoded_pwn = decoded.decode()
            print(decoded_pwn)
            print(decoded_password)
            if decoded_password == decoded_pwn:
                extraction_zip = zipfile.ZipFile("{}.zip".format(savedas), mode='w', compression=zipfile.ZIP_DEFLATED)
                extraction_zip.extractall()
                extraction_zip.close()
                os.remove("{}.{}".format(Password_file, Password_file_extension))
                os.rename("{}.zip".format(savedas), "{}.locked".format(savedas))
            else:
                Coloured_text.colour("The password could not be matched with the password in the .locked file", YELLOW)

        else:
            os.rename("{}.locked".format(savedas), "{}.zip".format(savedas))
            try:
                password_zip = zipfile.ZipFile("{}.zip".format(savedas), "r")
                password_zip.extract("{}.{}".format(Password_file, Password_file_extension))
                password_zip.close()
                os.rename("{}.zip".format(savedas), "{}.locked".format(savedas))
                try:
                    Dummy_password = open("{}.{}".format(Password_file, Password_file_extension), "rb")
                    File_password = pickle.load(Dummy_password)
                    Dummy_password.close()
                    os.remove("{}.{}".format(Password_file, Password_file_extension))
                    decoded_password = base64.b64decode(File_password)
                    decoded_password = decoded_password.decode()
                    if password == decoded_password:
                        try:
                            winsound.PlaySound(correct_beep, winsound.SND_NODEFAULT)
                        except Exception:
                            Coloured_text.colour("Problem found", YELLOW)
                            Coloured_text.colour("Unable to find sound, the system welfare module may download this file",
                                                 YELLOW)
                            Coloured_text.colour("NOTE: If you have no internet, the system welfare will not be able to "
                                                "download the module, although it will wait until you have internet again",
                                                 YELLOW)
                        os.rename("{}.locked".format(savedas), "{}.zip".format(savedas))
                        extraction_zip = zipfile.ZipFile("{}.zip".format(savedas), mode='r',
                                                         compression=zipfile.ZIP_DEFLATED)
                        extraction_zip.extractall()
                        extraction_zip.close()
                        os.remove("{}.{}".format(Password_file, Password_file_extension))
                        os.rename("{}.zip".format(savedas), "{}.locked".format(savedas))
                    else:
                        winsound.Beep(32767, 10)
                        Coloured_text.colour("Incorrect Password", RED)

                except Exception:
                    try:
                        winsound.PlaySound(beep, winsound.SND_NODEFAULT)
                        Coloured_text.colour("Problem found", YELLOW)
                        Coloured_text.colour("The password in this may be corrupt which makes it unreadable", YELLOW)
                        try:
                            os.remove("{}.{}".format(Password_file, Password_file_extension))
                        except Exception:
                            pass
                        return
                    except Exception:
                        winsound.Beep(32767, 10)
                        Coloured_text.colour("2 Problems found", YELLOW)
                        Coloured_text.colour("1) The password in this file may be corrupt", YELLOW)
                        Coloured_text.colour("2) Unable to find sound, the system welfare module may download this file",
                                             YELLOW)
                        Coloured_text.colour("NOTE: If you have no internet, the system welfare will not be able to "
                                              "download the module, although it will wiat until you have internet again",
                                             YELLOW)
                        try:
                            os.remove("{}.{}".format(Password_file, Password_file_extension))
                        except Exception:
                            pass
                        return

            except zipfile.BadZipfile:
                try:
                    os.rename("{}.zip".format(savedas), "{}.locked".format(savedas))
                    os.remove("{}.{}".format(Password_file, Password_file_extension))
                except Exception:
                    pass
                winsound.Beep(32767, 10)
                Coloured_text.colour("The file you have selected is corrupt!", YELLOW)


            except FileNotFoundError:
                try:
                    os.rename("{}.zip".format(savedas), "{}.locked".format(savedas))
                    os.remove("{}.{}".format(Password_file, Password_file_extension))
                except Exception:
                    pass
                Coloured_text.colour("System could not find required file", YELLOW)

            except PermissionError:
                try:
                    os.rename("{}.zip".format(savedas), "{}.locked".format(savedas))
                    os.remove("{}.{}".format(Password_file, Password_file_extension))
                except Exception:
                    pass
                Coloured_text.colour("Some process is using the file specified", YELLOW)

            except Exception:
                try:
                    os.rename("{}.zip".format(savedas), "{}.locked".format(savedas))
                    os.remove("{}.{}".format(Password_file, Password_file_extension))
                except Exception:
                    pass
    except Exception:
        raise Exception


def token(password: str, filename: str):
    try:
        os.rename("{}.locked".format(filename), "{}.zip".format(filename))
        extraction_zip = zipfile.ZipFile("{}.zip".format(filename), mode='r', compression=zipfile.ZIP_DEFLATED)
        extraction_zip.extract("{}.{}".format(Password_file, Password_file_extension))
        extraction_zip.close()
        os.rename("{}.zip".format(filename), "{}.locked".format(filename))
        password_file = open("{}.{}".format(Password_file, Password_file_extension), "rb")
        data = pickle.load(password_file)
        password_file.close()
        os.remove("{}.{}".format(Password_file, Password_file_extension))
        decoded = base64.b64decode(data)
        if decoded.decode() == password:
            try:
                winsound.PlaySound(correct_beep, winsound.SND_NODEFAULT)
            except Exception:
                Coloured_text.colour("Problem found", YELLOW)
                Coloured_text.colour("Unable to find sound, the system welfare module may download this file",
                                     YELLOW)
                Coloured_text.colour("NOTE: If you have no internet, the system welfare will not be able to "
                                  "download the module, although it will wait until you have internet again",
                                     YELLOW)
            encode = base64.b64encode(password.encode())

            mypassword = open("Password.txt", "wb")
            pickle.dump(encode, mypassword)
            mypassword.flush()
            mypassword.close()
            os.rename("Password.txt", "Password.pwn")
            try:
                os.remove("Password.txt")
            except Exception:
                pass
        else:
            Coloured_text.colour("Incorrect Password", RED)


    except Exception:
        try:
            os.rename("{}.zip".format(filename), "{}.locked".format(filename))
        except Exception:
            pass
        try:
            os.remove("{}.{}".format(Password_file, Password_file_extension))
        except Exception:
            pass


def safetywelfare():
    global Status
    current = "LockedFiles"
    Coloured_text.colour("Safety Welfare Module Started on {}".format(time.ctime()), BOLD)
    while active == True:
        if os.path.isdir("LockedFiles") == False:
            Coloured_text.colour("Program Haulted by Safety Welfare Module: Unable to find nessasarry files", YELLOW)
            x = input("Do you want to download these files? (y/n):")
            if x.lower() == "n":
                input("Press ENTER to exit")
                Status = False
            else:
                while True:
                    webbrowser.open_new_tab("http://privserver.epizy.com/LockedFiles.zip")
                    Coloured_text.colour("Please unzip the files and put the folder in this path without modifing anything", BOLD)
                    input("Press ENTER once done: ")
                    if os.path.isdir("LockedFiles") == True:
                        break
                    else:
                        Coloured_text.colour("We still can't find the important files", YELLOW)
                        continue



def shell(cmd):
    global active
    if cmd == "?" or cmd == "/":
        print()
        Coloured_text.colour("[LOCK]: Lock a file", BOLD)
        Coloured_text.colour("Usage: 'lock:<filename>'", YELLOW)
        print()
        Coloured_text.colour("[jUNLOCK]: Unlock a file", BOLD)
        Coloured_text.colour("Usage: 'junlock:<filename>' to unlock with password ; 'junlock:<filename>:pwn", YELLOW)
        print()
        Coloured_text.colour("[jTOKEN]: Create a token so that you don't need to enter a password everytime to open the file", BOLD)
        Coloured_text.colour("Usage: 'jtoken:<filename>'", YELLOW)
    elif cmd.lower() == "credits":
        Coloured_text.colour("Sounds:", CYAN)
        Coloured_text.colour("Correct Beep sound: https://www.fesliyanstudios.com/sound-effects-search.php?q=correct+beep", BOLD)
        Coloured_text.colour("More Info:", BOLD)
        Coloured_text.colour("Title: 5. Camera Beep Sound Effect", YELLOW)
        Coloured_text.colour("Keywords: Tools > Camera Taking Picture", YELLOW)
        Coloured_text.colour("Only sound: http://www.fesliyanstudios.com/soundeffects/2019-02-25/Original/Camera-Longer-Beep-With-Shutter-www.fesliyanstudios.com.mp3", YELLOW)
        print()
        Coloured_text.colour("Beep sound: https://www.soundjay.com/censor-beep-sound-effect.html", BOLD)
        Coloured_text.colour("More Info:", BOLD)
        Coloured_text.colour("Title: Censor Beep 1 Bleep censor sound (0.25s)", YELLOW)
        Coloured_text.colour("Keywords: bleep out, bleeping, censored, censorship", YELLOW)
        Coloured_text.colour("Only sound: https://www.soundjay.com/misc/sounds/censor-beep-01.mp3", YELLOW)
        print()
        print()
        Coloured_text.colour("Coding/Styling", CYAN)
        Coloured_text.colour("Rowexe", BOLD)
        Coloured_text.colour("More Info: ", BOLD)
        Coloured_text.colour("Email: Rowexe7@gmail.com", YELLOW)
    elif cmd.lower() == "exit":
        active = False
    elif "lock" in cmd.lower() and "unlock" not in cmd.lower() and "jlock" not in cmd.lower():
        if "lock:" in cmd.lower() and "<filename>" not in cmd.lower():
            passkey = input("Please select a password: ")
            save = cmd[5:]
            if ".locked" in save:
                save = save[:-7]

            files_list = []
            while True:
                files = input("Press 'a' to add files, 'e' to exit: ")
                if files.lower() == "a":
                    file_path = filedialog.askopenfilename()
                    files_list.append(file_path)
                elif files.lower() == "e":
                    break
                else:
                    continue

            if files_list == [""]:
                Coloured_text.colour("You did not select anything!", YELLOW)
                return "Unselected"
            else:
                locked(password=passkey, saveas=save, allfiles=files_list)
        else:
            if "<filename>" in cmd.lower():
                Coloured_text.colour("Please enter a file name you would like to save your file as in the <filename> field", YELLOW)
            else:
                Coloured_text.colour("Invalid usage", YELLOW)

    elif "junlock" in cmd.lower():
        global new_cmd
        if "unlock:" in cmd.lower() and "<filename>" not in cmd.lower():
            if ":pwn" in cmd.lower():
                if ".locked" in cmd.lower():
                    new_cmd = cmd[8:-11]
                else:
                    new_cmd = cmd[8:-4]
                while True:
                    file = input("Enter file name (eg: password.pwn): ")
                    if ".pwn" in file:
                        if os.path.isfile(file) == True:
                            if ".pwn" in file:
                                print(file)
                                file = file[:-4]
                            break
                        else:
                            continue
                    else:
                        if os.path.isfile("{}.pwn".format(file)) == True:
                            break
                        else:
                            continue


                try:
                    os.remove("{}.txt".format(file))
                except Exception:
                    pass
                os.rename("{}.pwn".format(file), "{}.txt".format(file))
                filer = open("{}.txt".format(file), "rb")
                passcode = pickle.load(filer)
                filer.close()
                os.rename("{}.txt".format(file), "{}.pwn".format(file))
                unlocked(password=passcode, savedas=new_cmd, pwn=True)
            else:
                passkey = input("Please enter password: ")
                save = cmd[8:]
                if ".locked" in save:
                    save = save[:-7]
                unlocked(passkey, save, pwn=False)
        else:
            if "<filename>" in cmd.lower():
                Coloured_text.colour("Please enter a file name you would like to save your file as in the <filename> field", YELLOW)
            else:
                Coloured_text.colour("Invalid usage", YELLOW)
    elif "jtoken:" in cmd.lower():
        if "<filename>" not in cmd.lower():
            save = cmd[7:]
            password = input("Enter password: ")
            if ".locked" in save:
                save = save[:-7]
            token(password, save)

        else:
            Coloured_text.colour("Please enter a file name you would like to save your file as in the <filename> field", YELLOW)



    else:
        Coloured_text.colour("Command Not found", BOLD)


def main():
    Coloured_text.colour("Shell - Current Version ; v3.0.0 - PRE-RELEASE - Version Release Date ;  2022-03-8 - Creator: Rowexe (https://www.github.com/Rowexe)", GREEN)
    Coloured_text.colour("Use / or ? for commands ; credits for credits", GREEN)
    winsound.MessageBeep()
    while active == True:
        shell_cmd = input("SHELL >>>")
        shell(shell_cmd)


thread1 = threading.Thread(target=safetywelfare)
thread2 = threading.Thread(target=main)

thread1.start()
thread2.start()

thread1.join()
thread2.join()