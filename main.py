import tkinter as tk
import random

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

def key_block(n):
    '''
    Назначить весовые коэффициенты символам, генерировать с учётом, 
    чтобы среднее значение суммы из одного блока попало в интервал. 
    Пример: пусть A=1, B=2,… 
    Пусть интервал – 10…15 -> YAND-NZCQ-WGIK -> Средние значения: 11-15-12
    '''
    symbols = [chr(i) for i in range(65, 90)]
    values = list(range(1,27))
    block = ''
    block_values = []

    while len(block) < n:
        char = random.choice(symbols)
        block_values.append(values[symbols.index(char)])
        block += char
        if len(block) == n: 
            block_values_medium = sum(block_values) / len(block_values)
            in_range = 10 <= block_values_medium <= 15
            if in_range:
                print(block_values)
                print(block_values_medium)
                block += '-'
                return block
            else:
                block = ''
                block_values.clear()

def key():
    '''
    XXXXX-XXXX-XXXX
    '''
    key = ''

    key += key_block(5)
    key += key_block(4)
    key += key_block(4)

    return key[:-1] # remove last '-'

def generate_key():
    key_text = key()
    key_lbl.configure(text = key_text)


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

# Key generator 

key_frame = tk.Frame(bg_canvas)
key_frame.pack(padx=50, fill=tk.X, expand=True)

key_lbl = tk.Label(key_frame, text= 'Press the button to generate key', bg = 'black', fg='white',font=('Times New Roman', 18))
key_lbl.pack(fill=tk.X,expand=True, side=tk.LEFT)



gen_btn = tk.Button(key_frame, text= 'Generate Key',font=('Times New Roman', 12), command=generate_key)
gen_btn.pack(side=tk.LEFT)


window.mainloop()
