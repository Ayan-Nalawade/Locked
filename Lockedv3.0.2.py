###########################################################################
# Auther : Rowexe (www.github.com/Rowexe)                                 #
# LOCKED Project start date : 2022-03-08 (Year-Month-Date)                #
# Lockedv3.0.2 Start date : 2022-03-20                                    #
#                                                                         #
# Notices / Warnings                                                      #
# NOTICE: No code in here should be copied to be used somewhere else!     #
# WARNING: This code is a property of rowexe and rowexe ONLY              #
#                                                                         #
#                                                                         #
# VERSION : 3.0.2 Shell based PRE-RELEASE                                 #
###########################################################################

import threading
import time
import base64
import zipfile
import qrcode
import cv2
import getpass
import os
import colorama
import pickle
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

# Password file extension

filename_password = "EJ458"
filename_password_extension = ".pwn"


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


def authenticodeFORlocked():
    stringrequired = "{} on {}".format(getpass.getuser(), time.ctime());encoded = base64.a85encode(stringrequired.encode())
    img=qrcode.make(encoded);img.save('authenticodeFORlocked.png')
# Creates a QRcode for authenticating 'orignalness'

# print(Coloured_text.colour("Authenticating", GREEN))
Coloured_text.colour("Authenticating", GREEN)
time.sleep(1)
# Print status for user 'authenticating' in this case

if os.path.isfile("authenticodeFORlocked.png") == True:
    img=cv2.imread("authenticodeFORlocked.png");det=cv2.QRCodeDetector();val, pts, st_code=det.detectAndDecode(img)
    strformat = base64.a85decode(val)
    if "on" in strformat.decode():
        if getpass.getuser() in strformat.decode():
            if "{} on ".format(getpass.getuser()) in strformat.decode():
                Coloured_text.colour("Authenticated", GREEN)
            else:os.remove('authenticodeFORlocked.png');authenticodeFORlocked();Coloured_text.colour("Issues found, but were fixed", YELLOW)
        else:os.remove('authenticodeFORlocked.png');authenticodeFORlocked();Coloured_text.colour("Issues found, but were fixed", YELLOW)
    else:os.remove('authenticodeFORlocked.png');authenticodeFORlocked();Coloured_text.colour("Issues found, but were fixed", YELLOW)
else:authenticodeFORlocked();Coloured_text.colour("New authenticode file was created as the existing one was not present or was deleted", GREEN)

# Check if the file 'authenticodeFORlocked.png' is orignal and/or even exists in the first place

def lock(filename: str, passkey: str, allfiles: list):
    """
    Lock files
    :param filename: Enter what the file should be called
    :param passkey: The passkey entered by the user
    :param allfiles: The list of all the files which have been selected by the user
    :return:
    """
    for each_file in allfiles:
        if os.path.isfile(each_file) == True:
            if os.path.isfile("{}".format(filename)) == True:
                os.rename("{}.locked".format(filename), "{}.zip".format(filename))
            myzip = zipfile.ZipFile("{}.zip".format(filename), mode='w', compression=zipfile.ZIP_DEFLATED)
            myzip.write(each_file)
            myzip.close()
            os.rename("{}.zip".format(filename), "{}.locked".format(filename))


    if os.path.isfile("{}.locked".format(filename)) == True:
        passwordfile = open("{}.txt".format(filename_password), "wb")
        encoded = base64.a85encode(passkey.encode())
        pickle.dump(encoded, passwordfile)
        passwordfile.flush()
        passwordfile.close()
        os.rename("{}.txt".format(filename_password),"{}{}".format(filename_password, filename_password_extension))
        os.rename("{}.locked".format(filename), "{}.zip".format(filename))
        myzip = zipfile.ZipFile("{}.zip".format(filename), mode="w", compression=zipfile.ZIP_DEFLATED)
        myzip.write("{}{}".format(filename_password, filename_password_extension))
        myzip.close()
        os.rename("{}.zip".format(filename), "{}.locked".format(filename))
    else:
        Coloured_text.colour("FATAL WARNING: File not found, file is currently NOT protected, this may make it "
                             "accessible for attacks", RED)



def unlock(filename: str, passkey: str, allfiles: list):
    """
    Unlock files
    :param filename: Enter what the file was called when it was created
    :param passkey: The passkey the user thinks it is
    :param allfiles: How many files should be retrieved
    :return:
    """
    os.rename("{}.locked".format(filename), "{}.zip".format(filename))
    myzip = zipfile.ZipFile("{}.zip".format(filename), mode="r", compression=zipfile.ZIP_DEFLATED)
    myzip.extract("{}{}".format(filename_password, filename_password_extension))
    myzip.close()
    os.rename("{}.zip".format(filename), "{}.locked".format(filename))
    os.rename("{}{}".format(filename_password, filename_password_extension), "{}.txt".format(filename_password))
    filepassword = open("{}.txt".format(filename_password), "rb")
    data_encoded = pickle.load(filepassword)
    filepassword.close()
    try:
        os.remove("{}.txt".format(filename_password))
    except Exception:
        pass
    try:
        os.remove("{}{}".format(filename_password, filename_password_extension))
    except Exception:
        pass
    decoded = base64.a85decode(data_encoded)
    # File Password extraction

    if passkey == decoded:
        for eachfile in allfiles:
            os.rename("{}.locked".format(filename), "{}.zip".format(filename))
            myzip = zipfile.ZipFile("{}.zip".format(filename), mode="r", compression=zipfile.ZIP_DEFLATED)
            myzip.extract(eachfile)
            myzip.close()
            os.rename("{}.zip".format(filename), "{}.locked".format(filename))
    else:
        Coloured_text.colour("Incorrect password", YELLOW)

def lpcs(processMP, input_list: list):
    """
    Start's the threading process
    :param processMP: Enter if you want to lock or unlock the file
    :param input_list: Enter any input that the process has to call
    :return:
    """
    global myfiles
    global retrivedfiles
    filename, passkey = input_list
    quit(user_standpoint_shell)
    if processMP == "mlock":
        myfiles = []
        while True:
            ask = input("Press 'a' to add new files, 'e' to exit or stop adding files")
            if ask.lower() == "a":
                file = filedialog.askopenfilename()
                if os.path.isfile(file) == True:
                    myfiles.append(file)
                else:
                    Coloured_text.colour("Path is not recognizable by the system!", RED)
            elif ask .lower() == "e":
                break
            else:pass

        Coloured_text.colour("Process has started, time should be taken as per file size detected", GREEN)
        thread1 = threading.Thread(target=lock, args=(filename, passkey, myfiles), daemon=True)
        thread2 = threading.Thread(target=user_standpoint_shell, daemon=False)

        thread1.start()
        thread2.start()
        thread1.join()
        thread2.join()
    if processMP == "junlock":
        myfiles = []
        allfiles = []
        retrivedfiles = []
        os.rename("{}.locked".format(filename), "{}.zip".format(filename))
        myzip = zipfile.ZipFile("{}.zip".format(filename), mode='r', compression=zipfile.ZIP_DEFLATED)
        allfiles.append(myzip.namelist())
        print(".locked file listing:-")
        for eachitem in allfiles:
            if eachitem == "{}{}".format(filename_password, filename_password_extension):
                pass
            else:
                print(eachitem)

        while True:
            ask = input("Enter files to be extracted, enter '*' to extract all: ")

            if ask.lower() == "*":
                retrivedfiles.append(allfiles)
                break
            else:
                ask2 = input("Enter file name: ")

                if ask2 in allfiles and ask2 != "{}{}".format(filename_password, filename_password_extension):
                    retrivedfiles.append(ask2)
                    continue
                else:
                    if ask2 == "{}{}".format(filename_password, filename_password_extension):
                        Coloured_text.colour(">:O you have found our password file, we will just act as if we did "
                                             "not hear that and ignore that request", YELLOW)
                        continue
                    else:
                        Coloured_text.colour("The file you have entered is not in the .locked file", YELLOW)
                        continue

        Coloured_text.colour("Process has started, time should be taken as per file size detected", GREEN)
        thread1 = threading.Thread(target=lock, args=(filename, passkey, retrivedfiles), daemon=True)
        thread2 = threading.Thread(target=user_standpoint_shell, daemon=False)

        thread1.start()
        thread2.start()
        thread1.join()
        thread2.join()





def shell(cmd):
    if cmd == "/" or "?":
        print()
        Coloured_text.colour("[mLOCK]: Lock a file", BOLD)
        Coloured_text.colour("Usage: "'jlock:<filename>'"", BOLD)
        print()
        Coloured_text.colour("[jUNLOCK]: unlock a file", BOLD)
        Coloured_text.colour("Usage: "'junlock:<filename>'"", BOLD)
        print()
    if "mlock" in cmd.lower():
        file = cmd[5:]
        passkey = input("Enter password to the file: ")
        data = [];data.append(file);data.append(passkey)
        lpcs("mlock", data)
    if "junlock" in cmd.lower():
        file = cmd[7:]
        if ".locked" in file:
            file = file[-7:]
        passkey = input("Enter password to unlock the file: ")
        data = [];data.append(file);data.append(passkey)
        lpcs("junlock", data)



def user_standpoint_shell():
    print()
    Coloured_text.colour("Shell - 2022/02/20", BLUE)
    Coloured_text.colour("Use '/' or '?' for more info", BLUE)

    while True:
        global drive
        for letter in os.getcwd():
            drive = letter
            break
        user = input(r"SHELL @ {} drive >>>".format(drive))
        shell(user)
        # if "junlock" or "mlock" in user.lower():
        #     break




user_standpoint_shell()

