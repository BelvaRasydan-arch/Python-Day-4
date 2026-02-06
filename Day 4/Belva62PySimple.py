import PySimpleGUI as sg
import os.path

# 1. Definisikan Layout
file_list_column = [
    [
        sg.Text("Image Folder"),
        sg.In(size=(25, 1), enable_events=True, key="-FOLDER-"),
        sg.FolderBrowse(),
    ],
    [
        sg.Listbox(
            values=[], enable_events=True, size=(40, 20), key="-FILE LIST-"
        )
    ],
]

image_viewer_column = [
    [sg.Text("Choose an image from list on left:")],
    [sg.Text(size=(40, 1), key="-TOUT-")],
    [sg.Image(key="-IMAGE-")],
]

layout = [
    [
        sg.Column(file_list_column),
        sg.VSeparator(),
        sg.Column(image_viewer_column),
    ]
]

# 2. BUAT WINDOW (Sangat penting, sebelumnya ini terlewat)
window = sg.Window("Image Viewer", layout)

# 3. Event Loop
while True:
    event, values = window.read()
    
    # Keluar dari aplikasi
    if event == "Exit" or event == sg.WIN_CLOSED:
        break

    # Folder dipilih, buat daftar file (Pindahkan logika ke DALAM loop)
    if event == "-FOLDER-":
        folder = values["-FOLDER-"]
        try:
            file_list = os.listdir(folder)
        except:
            file_list = []

        fnames = [
            f for f in file_list
            if os.path.isfile(os.path.join(folder, f))
            and f.lower().endswith((".png", ".gif")) # Catatan: Tkinter bawaan terbatas pada PNG/GIF
        ]
        window["-FILE LIST-"].update(fnames)

    # File dipilih dari listbox
    elif event == "-FILE LIST-":
        try:
            filename = os.path.join(
                values["-FOLDER-"], values["-FILE LIST-"][0]
            )
            window["-TOUT-"].update(filename)
            window["-IMAGE-"].update(filename=filename)
        except Exception as e:
            print(f"Error: {e}")

window.close()
