import multiprocessing
import tkinter
import winsound
import webbrowser
import base64
import zipfile
import os
import pickle

filename = "python.exe"#"Lockedv3.0.2-GUI.exe" #TODO: CHANGE
name = "EJ458"
extension = ".txt"
extension_done = ".pwn"

def lock(filename: list, passkey: str, saveas: str):
    for each_file in filename:
        if os.path.isfile(each_file) == True:
            if os.path.isfile("{}.locked".format(saveas)) == True:
                os.rename("{}.locked".format(saveas),"{}.zip".format(saveas))
            myzip = zipfile.ZipFile('{}.zip'.format(saveas), mode='w', compression=zipfile.ZIP_DEFLATED)
            myzip.write(each_file)
            os.rename("{}.zip".format(saveas), "{}.locked".format(saveas))

    os.rename("{}.locked".format(saveas), "{}.zip".format(saveas))
    file = open("{}{}".format(name, extension), "wb")
    encode = base64.a85encode(passkey.encode())
    pickle.dump(encode, file)
    file.flush()
    file.close()
    os.rename("{}{}".format(name, extension), "{}{}".format(name, extension_done))
    os.rename("{}.locked".format(saveas),"{}.zip".format(saveas))
    myzip = zipfile.ZipFile('{}.zip'.format(saveas), mode='w', compression=zipfile.ZIP_DEFLATED)
    myzip.write("{}{}".format(name, extension_done))
    myzip.close()
    os.rename("{}.zip".format(saveas), "{}.locked".format(saveas))




def brain(task, filename: list, passkey: str, saveas: str):
    if task == "lock":
        if __name__ == "__main__":
            multiprocessing.freeze_support()

            thread = multiprocessing.Process(target=lock, args=(filename, passkey, saveas,))
            thread.start()
            thread.join()



def gui():
    loop = True
    while loop == True:
        window = tkinter.Tk()

        def lock_gui():
            total_file = []

            def add_files():
                from tkinter import filedialog
                file = filedialog.askopenfilename()
                total_file.append(file)

            def done_adding_files():
                from tkinter import filedialog
                file = filedialog.asksaveasfilename()
                window.destroy()
                brain(task="lock", filename=total_file, passkey=password, saveas=file)

            def close():
                window.destroy()
                main_l()


            window.update()
            frame = tkinter.Frame(window, relief="sunken", borderwidth=15, background="grey")
            frame.grid(row=1, column=1, sticky='ew', columnspan=3, rowspan=2)

            add = tkinter.Button(frame, text="Add file",command=add_files, background="sky blue")
            add.grid(row=0, column=0)

            done = tkinter.Button(frame, text="Done adding file(s)",command=done_adding_files, background="sky blue")
            done.grid(row=1, column=0)


            for i in range(2,4):
                empty_row = tkinter.Label(frame, text="", background="grey")
                empty_row.grid(row=i)

            passkeyprompt = tkinter.Entry(frame)
            passkeyprompt.grid(row=4)

            for i in range(5,8):
                empty_row2 = tkinter.Label(frame, text="", background="grey")
                empty_row2.grid(row=i)

            close = tkinter.Button(frame, text="Go back",command=close, background="yellow")
            close.grid(row=8, column=0)


        def unlock_gui():
            print("Unlock Gui")

        def reset_window_size_gui():
            window.geometry("150x250")
            window.maxsize(height=300, width=340)
            window.minsize(height=150, width=250)

        def close_btn():
            os.system("taskkill /im {} /f".format(filename))


        def main_l():
            try:
                window.title("Lockedv3.0.2 PRE-RELEASE")
                window.geometry("150x250")
                window.maxsize(height=300, width=340)
                window.minsize(height=150, width=250)
                window.configure(background='green')

                sunken_frame = tkinter.Frame(window, relief="sunken", borderwidth=15, background="grey")
                sunken_frame.grid(row=1, column=1, sticky='ew', columnspan=3, rowspan=2)

                lock_btn = tkinter.Button(sunken_frame, text="Lock file(s)",command=lock_gui, background="sky blue")
                lock_btn.grid(row=0, column=0)

                unlocklock_btn = tkinter.Button(sunken_frame, text="unlock file(s)",command=unlock_gui, background="sky blue")
                unlocklock_btn.grid(row=0, column=1)

                for i in range(1,4):
                    empty_row = tkinter.Label(sunken_frame, text="", background="grey")
                    empty_row.grid(row=i)

                lbl_utilities = tkinter.Label(sunken_frame, text="Utilities: ", fg="cyan", background="grey")
                lbl_utilities.grid(row=4, column=0)

                reset_size_btn = tkinter.Button(sunken_frame, text="Reset Window Size", command=reset_window_size_gui, background="yellow")
                reset_size_btn.grid(row=5, column=1)

                close_btn_btn = tkinter.Button(sunken_frame, text="Close", command=close_btn, background="yellow")
                close_btn_btn.grid(row=5, column=0)

                window.mainloop()
            except Exception:
                pass

        main_l()
gui()
