
import tkinter as tk
from tkinter import ttk, messagebox
import math

class ProfessionalCalculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Professional Scientific Calculator")
        self.root.geometry("900x700")
        self.root.configure(bg="#1e1e1e")

        self.expression = ""
        self.memory = 0

        self.entry = tk.Entry(root, font=("Arial", 24), justify="right")
        self.entry.pack(fill="x", padx=10, pady=10, ipady=15)

        top = tk.Frame(root, bg="#1e1e1e")
        top.pack(fill="both", expand=True)

        self.btn_frame = tk.Frame(top, bg="#1e1e1e")
        self.btn_frame.pack(side="left", padx=10)

        self.history = tk.Text(top, width=35, bg="black", fg="lime")
        self.history.pack(side="right", fill="both", expand=True, padx=10)

        buttons = [
            ("MC", self.mc), ("MR", self.mr), ("M+", self.mplus), ("C", self.clear), ("⌫", self.backspace),
            ("sin", lambda:self.scientific("sin")), ("cos", lambda:self.scientific("cos")), ("tan", lambda:self.scientific("tan")), ("√", lambda:self.scientific("sqrt")), ("x²", lambda:self.scientific("square")),
            ("log", lambda:self.scientific("log")), ("ln", lambda:self.scientific("ln")), ("π", lambda:self.press(str(math.pi))), ("e", lambda:self.press(str(math.e))), ("%", self.percent),
            ("7", lambda:self.press("7")), ("8", lambda:self.press("8")), ("9", lambda:self.press("9")), ("/", lambda:self.press("/")), ("n!", self.factorial),
            ("4", lambda:self.press("4")), ("5", lambda:self.press("5")), ("6", lambda:self.press("6")), ("*", lambda:self.press("*")), ("^", lambda:self.press("**")),
            ("1", lambda:self.press("1")), ("2", lambda:self.press("2")), ("3", lambda:self.press("3")), ("-", lambda:self.press("-")), ("=", self.calculate),
            ("0", lambda:self.press("0")), (".", lambda:self.press(".")), ("(", lambda:self.press("(")), (")", lambda:self.press(")")), ("+", lambda:self.press("+")),
        ]

        r=c=0
        for text, cmd in buttons:
            b=tk.Button(self.btn_frame,text=text,width=8,height=2,font=("Arial",12,"bold"),command=cmd)
            b.grid(row=r,column=c,padx=3,pady=3)
            c+=1
            if c>4:
                c=0
                r+=1

        conv = tk.Frame(root,bg="#1e1e1e")
        conv.pack(pady=5)

        tk.Button(conv,text="m→km",command=self.m_to_km).pack(side="left",padx=2)
        tk.Button(conv,text="km→m",command=self.km_to_m).pack(side="left",padx=2)
        tk.Button(conv,text="kg→g",command=self.kg_to_g).pack(side="left",padx=2)
        tk.Button(conv,text="g→kg",command=self.g_to_kg).pack(side="left",padx=2)

        root.bind("<Return>", lambda e:self.calculate())
        root.bind("<BackSpace>", lambda e:self.backspace())

    def press(self,v):
        self.expression += str(v)
        self.entry.delete(0,tk.END)
        self.entry.insert(0,self.expression)

    def clear(self):
        self.expression=""
        self.entry.delete(0,tk.END)

    def backspace(self):
        self.expression=self.expression[:-1]
        self.entry.delete(0,tk.END)
        self.entry.insert(0,self.expression)

    def calculate(self):
        try:
            result=str(eval(self.expression))
            self.history.insert(tk.END,f"{self.expression} = {result}\n")
            self.entry.delete(0,tk.END)
            self.entry.insert(0,result)
            self.expression=result
        except Exception:
            self.entry.delete(0,tk.END)
            self.entry.insert(0,"Error")
            self.expression=""

    def scientific(self, func):
        try:
            v=float(eval(self.entry.get()))
            if func=="sin": r=math.sin(math.radians(v))
            elif func=="cos": r=math.cos(math.radians(v))
            elif func=="tan": r=math.tan(math.radians(v))
            elif func=="sqrt": r=math.sqrt(v)
            elif func=="log": r=math.log10(v)
            elif func=="ln": r=math.log(v)
            elif func=="square": r=v**2
            self.entry.delete(0,tk.END)
            self.entry.insert(0,str(round(r,10)))
            self.expression=str(r)
            self.history.insert(tk.END,f"{func}({v})={r}\n")
        except Exception:
            self.entry.delete(0,tk.END)
            self.entry.insert(0,"Error")

    def factorial(self):
        try:
            r=math.factorial(int(float(self.entry.get())))
            self.entry.delete(0,tk.END)
            self.entry.insert(0,str(r))
            self.expression=str(r)
        except:
            pass

    def percent(self):
        try:
            r=float(self.entry.get())/100
            self.entry.delete(0,tk.END)
            self.entry.insert(0,str(r))
            self.expression=str(r)
        except:
            pass

    def mc(self): self.memory=0
    def mr(self): self.press(str(self.memory))
    def mplus(self):
        try: self.memory += float(self.entry.get())
        except: pass

    def update_result(self,r):
        self.entry.delete(0,tk.END)
        self.entry.insert(0,str(r))
        self.expression=str(r)

    def m_to_km(self): self.convert(lambda x:x/1000,"km")
    def km_to_m(self): self.convert(lambda x:x*1000,"m")
    def kg_to_g(self): self.convert(lambda x:x*1000,"g")
    def g_to_kg(self): self.convert(lambda x:x/1000,"kg")

    def convert(self,fn,unit):
        try:
            v=float(self.entry.get())
            r=fn(v)
            self.update_result(r)
            self.history.insert(tk.END,f"{v} -> {r} {unit}\n")
        except:
            pass

root=tk.Tk()
ProfessionalCalculator(root)
root.mainloop()
