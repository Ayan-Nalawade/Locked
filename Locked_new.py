import zipfile
import os
import time
import threading
import webbrowser
import shutil
import colorama
import pickle
import shelve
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


def kernl():
    filewb = open("work.txt", "wb")
    filerb = open("work.txt", "rb")
    while True:
        todo = []
        completed = []
        try:
            data = pickle.load(filerb)
            todo.append(data)

            for each_row in todo:
                if "logs" in each_row:
                    if "logs:on" in each_row:
                        dump1(command="logs", dumpas="logs", on_off=True)
                        completed.append("logs:on")
                        todo.remove("logs:on")
                    elif "logs:off" in each_row:
                        dump1(command="logs", dumpas="logs", on_off=False)
                        completed.append("logs:off")
                        todo.remove("logs:off")
                    else:
                        pass
                if "log" in each_row:
                    therow = each_row
                    temp_str = each_row[4:]
                    dump1(command="log", dumpas=temp_str, on_off=None)
                    completed.append(therow)
                    todo.remove(therow)

                if "lock" in each_row:
                    if "True" in each_row:
                        path = each_row[9:]
                        lock(path, folder=True, saved=path)
                    elif "False" in each_row:
                        path = each_row[10:]
                        lock(path, folder=False, saved=path)
                    else:
                        pass
        except EOFError:
            pass


def colour_print(text: str, effect: str) -> None:
    """
    Print `text` using the ANSI sequences to change colour, etc

    :param text: The text to print.
    :param effect: The effect we want.  One of the constants
        defined at the start of this module.
    """
    output_string = "{0}{1}{2}".format(effect, text, RESET)
    print(output_string)

def _colour(text: str, effect: str):
    colorama.init()
    colour_print(text, effect)
    colorama.deinit()

# Dump points

def dumper(what):
    """
    Dumps into the `work` file
    :param what:
    :return:
    """
    filewb = open("work.txt", "wb")
    filerb = open("work.txt", "rb")

    try:
        reader = pickle.load(filerb)
        total_cmd = []
        total_cmd.append(reader)
        total_cmd.append(what)
        pickle.dump(total_cmd, filewb)
        filewb.flush()
        filewb.close()
        filerb.close()
    except EOFError:
        total_cmd = []
        total_cmd.append(what)
        pickle.dump(total_cmd, filewb)


def dump1(command, dumpas, on_off):
    while True:
        filewb = open("Settings_locked.txt", "wb")
        filerb = open("Settings_locked.txt", "rb")
        try:
            shelf  = shelve.open("Logs_locked.txt", "w")
            shelf.close()
        except Exception:
            create = shelve.open("Logs_locked.txt", "c")
            create.close()
        log_point = shelve.open("Logs_locked.txt", "w")
        if command == "log":
            log_point["{} at {}".format(dumpas, time.ctime())] = ["{} at {}".format(dumpas, time.ctime())]
            log_point.sync()
            return "Updated:log"
        if command == "logs":
            if on_off == True:

                data = pickle.load(filerb)
                modified = []
                modified.append(data)

                for each_row in data:
                    if dumpas in each_row:
                        modified.remove(each_row)
                modified.append("{}:on".format(dumpas))
                pickle.dump(modified,filewb)
                filewb.flush()
                return "Updated:logs:on"
            else:
                data = pickle.load(filerb)
                modified = []
                modified.append(data)

                for each_row in data:
                    if dumpas in each_row:
                        modified.remove(each_row)
                modified.append("{}:off".format(dumpas))
                pickle.dump(modified,filewb)
                filewb.flush()
                return "Updated:logs:off"




# Shell

def shell(cmd: str):
    print()
    if cmd == "?":
        _colour("Following list of commands:", BOLD)
        print()
        _colour("[Lock]: Create a locked file", BOLD)
        _colour("Usage:", YELLOW)
        _colour("lock:<save file as>", BOLD)
        print()
        _colour("[Unlock]: Unlock a existing locked file", BOLD)
        _colour("Usage: ", YELLOW)
        _colour("unlock:<saved file name>", BOLD)
        print()
        _colour("[pwn]: Append the digital key to a file", BOLD)
        _colour("Usage: ", YELLOW)
        _colour("pwn:<file name>", BOLD)
        print()
        _colour("[logs]: Turn on or off a feature which auto deletes the log file if it goes above 50MB", BOLD)
        _colour("Usage: ", YELLOW)
        _colour("logs:on (turning it on) ; logs:off (turning it off)", BOLD)
        print()
    if "logs" in cmd.lower():
        if "logs:on" in cmd.lower():
            dumper("logs:on")
        elif "logs:off" in cmd.lower():
            dumper("logs:off")
    if "lock" in cmd.lower() and ":" in cmd.lower():
        password = input("Enter password: ")
        filename = cmd[5:]
        password_enterer(password=password, saved=filename)
        allfiles = []
        all_folders = []
        while True:
            filename_user = input("Press 'f' to add file, 'd' to add folder, 'e' to exit: ")
            if filename_user.lower() == "f":
                file = filedialog.askopenfilename()
                dumper("lock:False:{}".format(file))
                allfiles.append(file)
            elif filename_user.lower() == "d":
                file = filedialog.askdirectory()
                dumper("lock:True:{}".format(file))
                all_folders.append(file)
            elif filename_user.lower() == "e":
                break
            else:
                continue
        _colour("Appended files:", BOLD)
        _colour("NAME | SIZE", YELLOW)
        for each in allfiles:
            path = os.path.getsize(each)
            _colour("{} | {} bytes".format(each, path), YELLOW)
        for each in all_folders:
            path = os.path.getsize(each)
            _colour("{} | {} bytes".format(each, path), YELLOW)
    if "unlock" in cmd.lower():
        path = cmd[6:]
        if ".locked" in path:
            pass
        else:
            path = "{}.locked".format(path)
        password = input("Enter password: ")
        unlock(password, path)




# Password

def password_enterer(password: str, saved: str) -> str:
    """
    Appends the password to the zip file
    :param password: Enter the user specified password
    :return:
    """
    try:
        file = open("EJ458.txt", "wb")
        pickle.dump(password, file)
        file.flush()
        file.close()

        with zipfile.ZipFile('{}.zip'.format(saved), 'w') as zipF:
            zipF.write("EJ458.txt", compress_type=zipfile.ZIP_DEFLATED)
        os.rename("{}.zip".format(saved), "{}.locked".format(saved))
        os.remove("EJ458.txt")
        return "Successful"
    except Exception:
        try:
            os.remove("EJ458.txt")
            return "Error"
        except:
            return "Error:UnableToDelete"

# LOCK the files

def lock(file: str, folder: bool, saved: str) -> str:
    """
    Lock the original file provided by the commitedkernl
    :param file: Enter complete file/folder name
    :param folder: Specify if you want the `file` is a folder path or a actuall file ID
    :return:
    """

    if folder == True:
        try:
            os.rename("{}.locked".format(saved), "{}.zip".format(saved))
            files = os.listdir(file)
            with zipfile.ZipFile('{}.zip'.format(saved), 'w') as zipF:
                for eachfile in files:
                    zipF.write(eachfile, compress_type=zipfile.ZIP_DEFLATED)
            os.rename("{}.zip".format(saved), "{}.locked".format(saved))
        except Exception:
            try:
                os.rename("{}.zip".format(saved), "{}.locked".format(saved))
                return "Error:Locked"
            except Exception:
                return "Error:Unlocked"
    elif folder == False:
        with zipfile.ZipFile('{}.zip'.format(saved), 'w') as zipF:
            zipF.write(file, compress_type=zipfile.ZIP_DEFLATED)
        os.rename("{}.zip".format(saved), "{}.locked".format(saved))
    else:
        return "Invalid Type"

# UNLOCK the files

def unlock(password: str, only_filename: str) -> str:
    """
    Unlock the file
    :param file: Which file is to be unlocked
    :param password: The user specified password
    :param only_filename: Only the file name required
    :return:
    """

    try:
        try:
            os.rename("{}.locked".format(only_filename), "{}.zip".format(only_filename))
            my_zipfile = zipfile.ZipFile("{}.zip".format(only_filename), mode='r', compression=zipfile.ZIP_DEFLATED)

            my_zipfile.extract('EJ458.txt')
            os.rename("{}.zip".format(only_filename), "{}.locked".format(only_filename))
            try:
                mypasswordfile = open("EJ458.txt", "rb")
                filedpassword = pickle.load(mypasswordfile)
                mypasswordfile.close()

                if password == filedpassword:
                    try:
                        os.rename("{}.locked".format(only_filename), "{}.zip".format(only_filename))
                        extraction_all = zipfile.ZipFile("{}.zip".format(only_filename), mode='r', compression=zipfile.ZIP_DEFLATED)
                        extraction_all.extractall()
                        os.rename("{}.zip".format(only_filename), "{}.locked".format(only_filename))
                        try:
                            os.remove("EJ458.txt")
                            return "Extract-Complete"
                        except Exception:
                            return "Extract-Complete:RemoveError"
                    except Exception:
                        try:
                            os.rename("{}.zip".format(only_filename), "{}.locked".format(only_filename))
                            return "Error:Renamed"
                        except Exception:
                            return "Erorr:Unrenamed"
                else:
                    return "Incorrect_Password"
            except Exception:
                try:
                    os.remove("EJ458.txt")
                except Exception:
                    return "Error:Unchecked"


        except Exception:
            return "Unpack Error"
    except Exception:
        return "Error"

def main():
    while True:
        user_cmd = input("SHELL >>>")
        shell(user_cmd)


thread1 = threading.Thread(target=main)
thread2 = threading.Thread(target=kernl)

thread1.start()
thread2.start()

thread1.join()
thread2.join()


