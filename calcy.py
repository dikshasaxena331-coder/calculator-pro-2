from tkinter import *
import math

expr = ""   # Global expression string
history_list = []  # Store calculation history

def press(key):
    global expr
    expr += str(key)
    display.set(expr)

def equal():
    global expr
    try:
        expr_eval = expr

        # Count how many trig functions add an EXTRA opening paren
        # (since math.sin(math.radians( is two "(" for one typed "(")
        extra_parens = expr_eval.count("sin(") + expr_eval.count("cos(") + expr_eval.count("tan(")

        # Replace simple names with math functions before evaluation
        expr_eval = expr_eval.replace("sin(", "math.sin(math.radians(") \
                              .replace("cos(", "math.cos(math.radians(") \
                              .replace("tan(", "math.tan(math.radians(") \
                              .replace("log(", "math.log10(") \
                              .replace("sqrt(", "math.sqrt(") \
                              .replace("fact(", "math.factorial(")

        # Add the missing closing parens for math.radians(...)
        expr_eval += ")" * extra_parens

        result = str(eval(expr_eval))
        display.set(result)
        history_list.append(expr + " = " + result)
        update_history()
        expr = ""
    except:
        display.set("error")
        expr = ""

def clear():
    global expr
    expr = ""
    display.set("")

def backspace():
    global expr
    expr = expr[:-1]
    display.set(expr)

# Insert functions as plain names
def sin(): press("sin(")
def cos(): press("cos(")
def tan(): press("tan(")
def log(): press("log(")
def sqrt(): press("sqrt(")
def square(): press("**2")
def cube(): press("**3")
def fact(): press("fact(")
def pi(): press(str(math.pi))
def e_const(): press(str(math.e))
def exp(): press("**")   # power operator

def update_history():
    history_box.delete(0, END)
    for item in history_list[-10:]:
        history_box.insert(END, item)

if __name__ == "__main__":
    root = Tk()
    root.title("Modern Scientific Calculator")
    root.geometry("800x500")
    root.configure(bg="#2C3E50")

    # Main frame
    frame = Frame(root, bg="#34495E", bd=8, relief="ridge")
    frame.pack(side=LEFT, fill="both", expand=True, padx=8, pady=8)

    # History frame
    history_frame = Frame(root, bg="#2C3E50", bd=8, relief="ridge")
    history_frame.pack(side=RIGHT, fill=Y, padx=8, pady=8)

    Label(history_frame, text="History", font=("Helvetica", 14, "bold"), bg="#2C3E50", fg="white").pack()
    history_box = Listbox(history_frame, font=("Helvetica", 12), width=28, height=20, bg="#ECF0F1", fg="black")
    history_box.pack(padx=5, pady=5)

    display = StringVar()
    entry = Entry(frame, textvariable=display, font=("Helvetica", 18), bg="#ECF0F1", fg="black", bd=8, relief="ridge")
    entry.grid(columnspan=6, ipadx=50, ipady=10, pady=8)

    # Button style
    def make_button(text, row, col, cmd, color="#1ABC9C"):
        Button(frame, text=text, fg="white", bg=color, font=("Helvetica", 12, "bold"),
               command=cmd, height=2, width=6, relief="groove", bd=4).grid(row=row, column=col, padx=2, pady=2)

    # Numbers keypad
    numbers = [('7',2,0),('8',2,1),('9',2,2),
               ('4',3,0),('5',3,1),('6',3,2),
               ('1',4,0),('2',4,1),('3',4,2),
               ('0',5,0),('.',5,1),('(',5,2),(')',5,3)]
    for (text,row,col) in numbers:
        make_button(text,row,col,lambda t=text: press(t),"#34495E")

    # Operators
    make_button('+',2,3,lambda: press("+"),"#E67E22")
    make_button('-',3,3,lambda: press("-"),"#E67E22")
    make_button('*',4,3,lambda: press("*"),"#E67E22")
    make_button('/',6,3,lambda: press("/"),"#E67E22")

    # Functions
    make_button('=',6,2,equal,"#27AE60")
    make_button('Clear',6,1,clear,"#C0392B")
    make_button('⌫',6,0,backspace,"#C0392B")

    make_button('sqrt',2,4,sqrt,"#8E44AD")
    make_button('square',3,4,square,"#8E44AD")
    make_button('cube',4,4,cube,"#8E44AD")
    make_button('log',5,4,log,"#8E44AD")
    make_button('exp',6,4,exp,"#8E44AD")
    make_button('π',5,5,pi,"#8E44AD")
    make_button('e',6,5,e_const,"#8E44AD")
    make_button('sin',2,5,sin,"#8E44AD")
    make_button('cos',3,5,cos,"#8E44AD")
    make_button('tan',4,5,tan,"#8E44AD")
    make_button('n!',6,5,fact,"#8E44AD")
    root.mainloop()