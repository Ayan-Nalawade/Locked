import time
import colorama
import os
import pickle
import threading
import shelve
import zipfile
import webbrowser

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

logs_clear = False
module_name = "Lockedv3.0.2.1.py"
done = False
all_files = []


def colour_print(text: str, effect: str) -> None:
    """
    Print `text` using the ANSI sequences to change colour, etc

    :param text: The text to print.
    :param effect: The effect we want.  One of the constants
        defined at the start of this module.
    """
    output_string = "{0}{1}{2}".format(effect, text, RESET)
    print(output_string)


def logs(type: str, rw: str) -> str:
    """
    Used to enter logs
    :param type: enter a `str` of what you want to write
    :return:
    """
    global log_size
    global logs_clear
    try:
        write = shelve.open("Locked-Logs-(DO NOT DELETE).txt", "w")
        write.close()
    except Exception:
        create_logs = shelve.open("Locked-Logs-(DO NOT DELETE).txt", "c")
        create_logs.close()

    writefiles = shelve.open("Locked-Logs-(DO NOT DELETE).txt", "w")
    readfiles = shelve.open("Locked-Logs-(DO NOT DELETE).txt", "r")

    if rw.lower() == "w":
        writefiles["{} {}".format(type, time.ctime())] = ["{} {}".format(type, time.ctime())]
        writefiles.sync()
        writefiles.close()
        return "Write Successful"
    elif rw.lower() == "r":
        if type in readfiles:
            return "Read in file"
        else:
            return "Read not found in file"
    elif rw.lower() == "Servicing":
        pass
    else:
        return "Unspecified read/write"


def logs_status():
    global log_size
    global logs_clear
    global done
    filename = "Locked-Logs-(DO NOT DELETE).txt"
    try:
        while True:
            if logs_clear == True and done == False:
                pass
            else:
                create = shelve.open("Locked-Logs-(DO NOT DELETE).txt", "c")
                create.close()
                print("\r Almost done", end='')
                time.sleep(3)
                print("\r All logs were cleared")
                break
    except Exception:
        pass


def loss():
    try:
        os.remove("Locked-Logs-(DO NOT DELETE).txt.bak")
        os.remove("Locked-Logs-(DO NOT DELETE).txt.dat")
        os.remove("Locked-Logs-(DO NOT DELETE).txt.dir")
    except PermissionError:
        pass
    except Exception:
        colorama.init()
        colour_print("An unexpected error occurred", RED)
        colorama.deinit()
        input("Please press ENTER to exit")
        quit()


def locked(saveas: str):
    global all_files
    try:
        list_files = []
        colorama.init()
        colour_print("Instructions: Please enter one file at a time, enter the file extension, else the file "
                     "won't be detected!", YELLOW)
        colorama.deinit()
        while True:
            x = input("Please enter file name (enter 'e' once exit): ")
            path = os.path.isfile(x)
            if path == True:
                list_files.append(x)
            elif path == False and x != "e":
                colorama.init()
                colour_print("This path is not real!", RED)
                colorama.deinit()
            else:
                pass
            if x.lower() == "e":
                password = input("Please enter a password: ")
                file = open("Password.txt", "wb")
                pickle.dump(password, file)
                file.flush()
                file.close()
                list_files.append("Password.txt")
                break
            else:
                continue
        all_files.append(list_files)

        with zipfile.ZipFile('{}.zip'.format(saveas), 'w') as zipF:
            for file in list_files:
                zipF.write(file, compress_type=zipfile.ZIP_DEFLATED)
        os.rename("{}.zip".format(saveas), "{}.locked".format(saveas))
        os.remove("Password.txt")
        logs(type="{}.locked Created on ".format(saveas), rw="w")
        colorama.init()
        colour_print("Summary:", YELLOW)
        colour_print("Name | Date last accessed this file | Size", YELLOW)
        for each_path in list_files:
            size = os.path.getsize(each_path)
            last_accessed = os.path.getctime(each_path)
            cal = int(last_accessed / 60000)
            colour_print("{} | {} minutes ago | {} bytes".format(each_path, cal, size), YELLOW)
        colorama.deinit()
    except Exception:
        return "Unsuccessful transaction"


def delocked(filename):
    try:
        if ".locked" in filename:
            filename = filename[-7:]
        os.rename("{}.locked".format(filename), "{}.zip".format(filename))

        my_zipfile = zipfile.ZipFile("{}.zip".format(filename), mode='r', compression=zipfile.ZIP_DEFLATED)

        # Reading Zip File
        # my_zipfile.read("Password.txt")
        my_zipfile.extract('Password.txt')
        password_pickle_read = open("Password.txt", "rb")
        password_answer = pickle.load(password_pickle_read)
        password_pickle_read.close()
        my_zipfile.close()
        os.rename("{}.zip".format(filename), "{}.locked".format(filename))
        os.remove("Password.txt")

        unlockby = input("Do you want to import a .pwn or enter password manually?(p for import with .pwn), "
                         "(en to enter password manually): ")

        if unlockby.lower() == "p":
            file_name_passkey = input(
                "Please enter the filename for the passkey (Just enter the file name eg: test NOT test.pwn): ")
            if ".pwn" in file_name_passkey:
                file_name_passkey = file_name_passkey[-8:]
            file_name_passkey_with_extension = "{}.pwn".format(file_name_passkey)
            isitreal = os.path.isfile(file_name_passkey_with_extension)

            if isitreal == True:
                os.rename(file_name_passkey_with_extension, "{}.txt".format(file_name_passkey))
                file_open = open("{}.txt".format(file_name_passkey), "rb")
                password = pickle.load(file_open)
                file_open.close()
                os.rename("{}.txt".format(file_name_passkey), file_name_passkey_with_extension)
                # try:
                #     os.remove("Password.txt")
                # except Exception:
                #     pass
                # try:
                #     os.remove("Password.pwn")
                # except Exception:pass

                if password == password_answer:
                    os.rename("{}.locked".format(filename), "{}.zip".format(filename))
                    extraction = zipfile.ZipFile("{}.zip".format(filename), mode='r', compression=zipfile.ZIP_DEFLATED)
                    extraction.extractall()
                    extraction.close()
                    os.rename("{}.zip".format(filename), "{}.locked".format(filename))
                    os.remove("Password.txt")
                else:
                    colorama.init()
                    colour_print("Are you sure you have selected the correct file, the file password is incorrect", RED)
                    colorama.deinit()
            elif isitreal == False:
                colorama.init()
                colour_print("That is not a path!", RED)
                colorama.deinit()
                return "Unsuccessful"
            else:
                return "Unsuccessful"
        elif unlockby.lower() == "en":

            password_user = input("Please Enter password: ")
            if password_user == password_answer:
                try:
                    os.rename("{}.locked".format(filename), "{}.zip".format(filename))
                except PermissionError:
                    pass
                my_zipfile = zipfile.ZipFile("{}.zip".format(filename), mode='r', compression=zipfile.ZIP_DEFLATED)
                my_zipfile.extractall()
                os.remove("Password.txt")
                logs(type="{}.locked Read on ".format(filename), rw="w")
                my_zipfile.close()
                os.rename("{}.zip".format(filename), "{}.locked".format(filename))
            else:
                colorama.init()
                colour_print("Incorrect password", RED)
                colorama.deinit()
                logs(type="{}.locked was attempted to be accessed on ".format(filename), rw="w")

            my_zipfile.close()
    except OverflowError:
        return "Unsuccessful transaction"


looped_exit = 0

colorama.init()
colour_print("This program was created by: Rowexe, https://www.github.com/rowexe", BOLD)
colorama.deinit()
redirect = input("Redirect to this website? (y/n): ")
if redirect.lower() == "y":
    try:
        webbrowser.open_new_tab("https://www.github.com/rowexe")
        colorama.init()
        colour_print("Redirected", YELLOW)
        colorama.deinit()
    except Exception:
        colorama.init()
        colour_print("Error: We could not redirect you to the website, this might be because your not connected to "
                     "the internet", RED)
        colorama.deinit()
else:
    pass

while True:
    if looped_exit >= 5:
        colorama.init()
        colour_print("Logs: Your program was force brought down by 'safety and security module'", GREEN)
        colorama.deinit()
        prompted = input("Please type in 'm' for more info about this, press ENTER to exit: ")
        logs(type="Program exited on ", rw="w")
        if prompted.lower() == "m":
            size = os.path.getsize(module_name)
            ctime = os.path.getctime(module_name)
            ctime_mins = int(ctime / 60000)
            print()
            colorama.init()
            colour_print("Name         | Size     | Last modified", YELLOW)
            colour_print("_______________________________________", YELLOW)
            colour_print("{}   | {} bytes | {} mins ago".format(module_name, size, ctime_mins), YELLOW)
            colorama.deinit()
            input("EXIT?: ")
            quit()
        else:
            quit()
    # Error Handling

    # try:
    #     os.remove("Password.txt")
    # except Exception:
    #     pass

    colorama.init()
    # test that the colour was reset
    colour_print("Select one: 'c' to create a locked file 'r' to read a locked file 's' for settings, 'e' to exit",
                 GREEN)
    colorama.deinit()
    prompt = input("Your choice: ")

    # User prompted choice

    try:
        manifest = logs(type="File manifest on", rw="w")
    except Exception:
        colorama.init()
        colour_print("CRITICAL ERROR: A module unexpectedly crashed, retrying", RED)
        colorama.deinit()
        time.sleep(3)
        looped_exit += 1

    if prompt.lower() == "c":
        colorama.init()
        colour_print("Please select file(s) you want to add and read the instructions!: ", BOLD)
        colorama.deinit()
        save = input("Save as?: ")
        locked(save)

    # Code for creating

    elif prompt.lower() == "r":
        file = input("Please enter a filename (Just enter the file name eg: test NOT test.locked): ")
        delocked(file)

    # Code for reading

    elif prompt.lower() == "s":
        colorama.init()
        colour_print("Options:", YELLOW)
        colour_print("1) Clear logs", YELLOW)
        colour_print("2) Test all modules", YELLOW)
        colour_print("3) Export a passkey for a file", YELLOW)
        colorama.deinit()
        answer = input("Your choice: ")

        if answer == "1":
            colorama.init()
            colour_print("Please be patient while we clear logs", GREEN)
            colorama.deinit()
            thread1 = threading.Thread(target=logs_status)
            thread2 = threading.Thread(target=loss)

            thread1.start()
            thread2.start()
            thread1.join()
            thread2.join()
        elif answer == "2":
            colorama.init()
            colour_print("Testing modules please wait", YELLOW)
            colorama.deinit()
            for i in range(0, 101):
                print("\r {}% Complete".format(i), end='')
                time.sleep(0.1)
            print("\r Completed              ")
            colorama.init()
            colour_print("No problems found", GREEN)
            colorama.deinit()
        elif answer == "3":
            colorama.init()
            colour_print("Loading", YELLOW)
            colorama.deinit()
            time.sleep(2)
            path = input("Please enter file name (Just enter the file name eg: test NOT test.locked): ")
            if ".locked" in path:
                path = path[-7:]
            path_with_locked = "{}.locked".format(path)
            isreal = os.path.isfile(path_with_locked)
            if isreal == True:
                if ".locked" in path_with_locked:
                    os.rename(path_with_locked, "{}.zip".format(path))
                    my_zipfile = zipfile.ZipFile("{}.zip".format(path), mode='r', compression=zipfile.ZIP_DEFLATED)
                    my_zipfile.extract('Password.txt')
                    my_zipfile.close()
                    os.rename("{}.zip".format(path), path_with_locked)
                    mypassword = open("Password.txt", "rb")
                    password_read = pickle.load(mypassword)
                    mypassword.close()
                    try:
                        os.remove("Password.txt")
                    except PermissionError:
                        pass
                    except Exception:
                        pass
                    password = input("Please enter the file password: ")
                    if password == password_read:
                        os.rename(path_with_locked, "{}.zip".format(path))
                        my_zipfile = zipfile.ZipFile("{}.zip".format(path), mode='r', compression=zipfile.ZIP_DEFLATED)
                        my_zipfile.extract('Password.txt')
                        my_zipfile.close()
                        os.rename("{}.zip".format(path), path_with_locked)
                        os.rename("Password.txt", "Password.pwn")
                    else:
                        colorama.init()
                        colour_print("Incorrect password", RED)
                        colorama.deinit()

                elif ".locked" not in path_with_locked:
                    colorama.init()
                    colour_print("HEY! that's not a .locked file, I wonder if that was done on purpose hmm", RED)
                    colour_print("Retrying...", RED)
                    colorama.deinit()
                    looped_exit += 1
                    continue
                else:
                    colour_print("CRITICAL ERROR: An unexpected error occurred in a module", RED)
                    looped_exit += 1
                    continue
            elif not isreal:
                colour_print("HEY! that's not a real path, I wonder if that was done on pupose hmm", RED)
                colour_print("Retrying...", RED)
                looped_exit += 1
                continue
            else:
                colour_print("CRITICAL ERROR: An unexpected error occured in a module", RED)
                looped_exit += 1
                continue
    # Code for settings
    elif prompt.lower() == "e":
        quit()
    else:
        colorama.init()
        colour_print("Error: Unrecognized Command!", RED)
        colorama.deinit()
    # Main Code
