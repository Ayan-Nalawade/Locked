import os
import base64
import time
import zipfile
import pickle
import colorama
from tkinter import filedialog


class ColourPrompt:
    def __init__(self):
        self.BLACK = '\u001b[30m'
        self.RED = '\u001b[31m'
        self.GREEN = '\u001b[32m'
        self.YELLOW = '\u001b[33m'
        self.BLUE = '\u001b[34m'
        self.MAGENTA = '\u001b[35m'
        self.CYAN = '\u001b[36m'
        self.WHITE = '\u001b[37m'
        self.RESET = '\u001b[0m'

        self.BOLD = '\u001b[1m'
        self.UNDERLINE = '\u001b[4m'
        self.REVERSE = '\u001b[7m'

    def colour(self, text: str, effect: str):
        global response
        if effect == "BLACK":
            response = self.BLACK
        elif effect == "RED":
            response = self.RED
        elif effect == "GREEN":
            response = self.GREEN
        elif effect == "YELLOW":
            response = self.YELLOW
        elif effect == "BLUE":
            response = self.BLUE
        elif effect == "MAGENTA":
            response = self.MAGENTA
        elif effect == "CYAN":
            response = self.CYAN
        elif effect == "WHITE":
            response = self.WHITE
        elif effect == "RESET":
            response = self.RESET
        elif effect == "BOLD":
            response = self.BOLD
        elif effect == "REVERSE":
            response = self.REVERSE
        else:
            return
        # Check colour entered and interpret it
        colorama.init()
        output_string = "{0}{1}{2}".format(response, text, self.RESET)
        print(output_string)
        colorama.deinit()


class Operations:
    def __init__(self, filename: str, passkey: str, allfiles: list):
        """
        Define the variables
        ` NOT FOR EXTERNAL USE OUTSIDE OF THIS CLASS `
        :param filename: `What should the file called`
        :param passkey: `Passkey Entered by the user`
        :param allfiles: `All the files selected by the user`
        """
        self.filename = filename
        self.passkey = passkey
        self.allfiles = allfiles
        self.pwdfilename = "EJ458"
        self.pwdfilenameformat = ".pwn"

    def lock(self):
        """
        Lock the files, required [var] at call level [__init__]
        :return:
        """
        global selectedfile
        global selectedpasskey
        global allfilesselected
        selectedfile = self.filename
        selectedpasskey = self.passkey
        allfilesselected = self.allfiles
        if ".locked" in selectedfile:
            selectedfile = selectedfile[-7:]
        # Module/Var(S)x2
        incomplete_files = []
        for each_file in allfilesselected:
            if os.path.isfile(each_file) == True:
                if os.path.isfile("{}\{}.locked".format(os.getcwd(), selectedfile)) == True:
                    os.rename("{}.locked".format(selectedfile), "{}.zip".format(selectedfile))
                myzip = zipfile.ZipFile("{}.zip".format(selectedfile), mode='w', compression=zipfile.ZIP_DEFLATED)
                myzip.write(each_file)
                myzip.close()
                os.rename("{}.zip".format(selectedfile), "{}.locked".format(selectedfile))
            else:
                incomplete_files.append(each_file)
        # Append and lock the file (Without the passcode)
        encode = base64.a85encode(selectedpasskey.encode())
        mypasscodedump = open("{}.txt".format(self.pwdfilename))
        pickle.dump(encode, mypasscodedump)
        mypasscodedump.flush()
        mypasscodedump.close()
        os.rename("{}.txt".format(self.pwdfilename), "{}{}".format(self.pwdfilename, self.pwdfilenameformat))
        # Put the passkey in the .locked file
        if os.path.isfile("{}.txt".format(self.pwdfilename)) == True: os.remove(
            "{}{}".format(self.pwdfilename, self.pwdfilenameformat))
        # If the passkey.txt file still exist, it will be deleted
        os.rename("{}.locked".format(selectedfile), "{}.zip".format(selectedfile))
        myzip = zipfile.ZipFile("{}.zip".format(selectedfile), mode="w", compression=zipfile.ZIP_DEFLATED)
        myzip.write("{}{}".format(self.pwdfilename, self.pwdfilenameformat))
        myzip.close()
        os.rename("{}.zip".format(selectedfile), "{}.locked".format(selectedfile))
        # Append the passkey to the file
        if os.path.isfile("{}{}".format(self.pwdfilename, self.pwdfilenameformat)) == True: os.remove(
            "{}{}".format(self.pwdfilename, self.pwdfilenameformat))
        if os.path.isfile("{}.zip".format(selectedfile)) == True: os.remove("{}.zip".format(selectedfile))
        # Check if passkey.pwn and filename.zip is still present, if yes delete them

    def unlock(self):
        """
        Unlock the files, required [var] at call level
        :return:
        """
        global selectedfile
        global selectedpasskey
        global allfilesselected
        selectedfile = self.filename
        selectedpasskey = self.passkey
        allfilesselected = self.allfiles
        # Module/Var(S)x2
        if ".locked" in selectedfile:
            selectedfile = selectedfile[-7:]
        os.rename("{}.locked".format(selectedfile), "{}.zip".format(selectedfile))
        extract = zipfile.ZipFile("{}.zip".format(selectedfile), mode="r", compression=zipfile.ZIP_DEFLATED)
        extract.extract("{}{}".format(self.pwdfilename, self.pwdfilenameformat))
        extract.close()
        os.rename("{}.zip".format(selectedfile), "{}.locked".format(selectedfile))
        os.rename("{}{}".format(self.pwdfilename, self.pwdfilenameformat), "{}.txt".format(self.pwdfilename))
        fileopen = open("{}.txt".format(self.pwdfilename), "rb")
        data = pickle.load(fileopen)
        fileopen.close()
        # Extract Password from the .locked file [Var: DATA (lowercase) has unprocessed data]
        if os.path.isfile("{}{}".format(self.pwdfilename, self.pwdfilenameformat)) == True: os.remove(
            "{}{}".format(self.pwdfilename, self.pwdfilenameformat))
        if os.path.isfile("{}.txt".format(self.pwdfilename)) == True: os.remove("{}.txt".format(self.pwdfilename))
        if os.path.isfile("{}.locked".format(selectedfile)) == True: os.remove("{}.locked".format(selectedfile))
        if os.path.isfile("{}.zip".format(selectedfile)) == True: os.remove("{}.zip".format(selectedfile))
        # Delete .pwn, .locked, .zip, .txt file(s) if present on the disk
        decoded = base64.a85decode(data)
        # Process var: DATA
        if os.path.isfile("{}{}".format(self.pwdfilename, self.pwdfilenameformat)) == True: os.remove(
            "{}{}".format(self.pwdfilename, self.pwdfilenameformat))
        if os.path.isfile("{}.txt".format(self.pwdfilename)) == True: os.remove("{}.txt".format(self.pwdfilename))
        # Delete .pwn, .locked, .zip, .txt file(s) if present on the disk
        if selectedpasskey == decoded:
            done_files = []
            for eachfile in allfilesselected:
                os.rename("{}.locked".format(selectedfile), "{}.zip".format(selectedfile))
                extract = zipfile.ZipFile("{}.zip".format(selectedfile), mode="w", compression=zipfile.ZIP_DEFLATED)
                extract.extract(eachfile)
                extract.close()
                os.rename("{}.zip".format(selectedfile), "{}.locked".format(selectedfile))
                done_files.append(eachfile)
            # Extract the wanted files
            colour = ColourPrompt()
            colour.colour(text="Summary", effect="GREEN")
            for i in range(0, 3): print()
            for each_done_file in done_files: colour.colour(text=each_done_file, effect="YELLOW")
            for i in range(0, 3): print()
            # Print the summary of what has just happened
            if os.path.isfile("{}{}".format(self.pwdfilename, self.pwdfilenameformat)) == True: os.remove(
                "{}{}".format(self.pwdfilename, self.pwdfilenameformat))
            if os.path.isfile("{}.txt".format(self.pwdfilename)) == True: os.remove("{}.txt".format(self.pwdfilename))
            if os.path.isfile("{}.locked".format(selectedfile)) == True: os.remove("{}.locked".format(selectedfile))
            if os.path.isfile("{}.zip".format(selectedfile)) == True: os.remove("{}.zip".format(selectedfile))
            # Delete .pwn, .locked, .zip, .txt file(s) if present on the disk
        else:
            colour = ColourPrompt();colour.colour(text="Incorrect Password", effect="RED")

def shell(cmd):
    Coloured_text = ColourPrompt()
    if cmd.lower() == "/" or "?":
        print()
        Coloured_text.colour("[mLOCK]: Lock a file", "BOLD")
        Coloured_text.colour("Usage: "'jlock:<filename>'"", "BOLD")
        print()
        Coloured_text.colour("[jUNLOCK]: unlock a file", "BOLD")
        Coloured_text.colour("Usage: "'junlock:<filename>'"", "BOLD")
        print()
    elif "mlock:" in cmd.lower():
        name = cmd[6:]
        files = []
        while True:
            ask = input("Press 'a' to add files, 'e' to exit: ")
            if ask.lower() == 'a':
                file = filedialog.askopenfilename()
                if os.path.isfile(file)==True: files.append(file)
                else:Coloured_text.colour(text="Incorrect Password", effect="RED")
            elif ask.lower() == "e":
                break
            else:pass
        passkeycode = input("Select a password: ")
        Operate = Operations(passkey=passkeycode, allfiles=files, filename=name)
        Operate.lock()

    elif "junlock:" in cmd.lower():
        name = cmd[8:]
        fileselect = []
        while True:
            ask = input("Press 's' to select files, '*' to select everything in the .locked file, 'e' to exit: ")
            if ask.lower() == "s":fileselect.append(ask)
            elif ask.lower() == "*":fileselect.append("ALL")
            elif ask.lower() == "e":break
            else:pass

        passkeycode = input("Enter the file password: ")
        Operate = Operations(passkey=passkeycode, allfiles=fileselect, filename=name)
        Operate.unlock()
        
def main():
    while True:shell(input("SHELL >>>"))

main()