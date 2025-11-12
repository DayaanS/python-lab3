import tkinter as tk
import threading

def init_gui():
    window = tk.Tk()
    window.geometry('576x360')
    window.title('Project Zomboid Key')
    init_frames(window)
    window.mainloop()
    return window

def init_frames(window):
    main_frame = tk.Frame(window)
    main_frame.pack(fill=tk.BOTH, expand=True)

    bg_img = tk.PhotoImage(file='bg.png')
    bg_lbl = tk.Label(window, image = bg_img)
    bg_lbl.pack(fill=tk.BOTH)
    return main_frame

def generate_key():
    key = 'test'

    '''
    Назначить весовые коэффициенты символам, генерировать с учётом, 
    чтобы среднее значение суммы из одного блока попало в интервал. 
    Пример: пусть A=1, B=2,… 
    Пусть интервал – 10…15 -> YAND-NZCQ-WGIK -> Средние значения: 11-15-12
    '''

    return key



w = 800
h = 500
window = tk.Tk()
window.geometry(f'{w}x{h}')
window.title('Project Zomboid Key')


main_frame = tk.Frame(window)
main_frame.pack(fill=tk.BOTH, expand=True)

# Background imgae 

bg_canvas = tk.Canvas(main_frame)
# bg_canvas.pack(fill = tk.BOTH, expand = True)

bg_img = tk.PhotoImage(file='bg.png')
bg_canvas.create_image(0, 0, image = bg_img, anchor = "nw")
bg_canvas.place(x=0, y=0, relwidth=1, relheight=1)

key_frame = tk.Frame(bg_canvas)
key_frame.pack(padx=50, fill=tk.X, expand=True)

key_text = generate_key()
key_lbl = tk.Label(key_frame, text= key_text, bg = 'black', fg='white',font=('Times New Roman', 18))
key_lbl.pack(fill=tk.X,expand=True, side=tk.LEFT)



gen_btn = tk.Button(key_frame, text= 'Generate Key',font=('Times New Roman', 12))
gen_btn.pack(side=tk.LEFT)


window.mainloop()
