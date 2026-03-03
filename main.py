import tkinter as tk
import random


def key_block(n):
    '''
    Назначить весовые коэффициенты символам, генерировать c учётом, 
    чтобы среднее значение суммы из одного блока попало в интервал. 
    Пример: пусть A=1, B=2,… 
    Пусть интервал 10…15 -> YAND-NZCQ-WGIK -> Средние значения: 11-15-12
    '''
    symbols = [chr(c) for c in range(65, 90)]
    values = list(range(1,27))
    block_text = ''

    while block_text == '':
        block = random.sample(symbols, n)
        block_values = [values[symbols.index(c)] for c in block]
        block_values_medium = sum(block_values) / n
        if 10 <= block_values_medium <= 15:
            print(f'{block_values}    {block_values_medium}') #for checking results
            block_text = ''.join(block)
            return block_text
        

def generate_key(key_lbl):
    # format: XXXXX-XXXX-XXXX
    key_text = f'{key_block(5)}-{key_block(4)}-{key_block(4)}'
    key_lbl.configure(text = key_text) 


def init_gui():
    window = tk.Tk()
    window.geometry('800x500')
    window.title('Project Zomboid Key')

    # background image
    bg_img = tk.PhotoImage(file = 'bg.png')
    bg_lbl = tk.Label(window, image=bg_img)
    bg_lbl.place(x=0, y=0, relwidth=1, relheight=1)

    # frame
    frame = tk.Frame(window)
    frame.place(relx=0.5, rely=0.5, anchor='center')

    # display key
    key_lbl = tk.Label(frame, 
                       text= 'Press the button to generate key', 
                       width=30, bg = 'black', fg='white',
                       font=('Times New Roman', 18,))
    key_lbl.pack(side=tk.LEFT)

    # button
    gen_btn = tk.Button(frame,text= 'Generate Key',command=lambda:generate_key(key_lbl), font=('Times New Roman', 12))
    gen_btn.pack(side=tk.LEFT)

    window.mainloop()


if __name__ == '__main__':
    init_gui()