import tkinter as tk
from tkinter import ttk, messagebox
from datetime import date, datetime
from cnlunardate import LunarDate

def to_date(is_lunar, y, m, d):
    if is_lunar:
        # convert lunar -> gregorian
        ld = LunarDate(y, m, d)
        return ld.toSolarDate()
    else:
        return date(y, m, d)

def calc():
    try:
        y1 = int(year1.get()); m1 = int(month1.get()); d1 = int(day1.get())
        y2 = int(year2.get()); m2 = int(month2.get()); d2 = int(day2.get())

        dt1 = to_date(var1.get()==1, y1, m1, d1)
        dt2 = to_date(var2.get()==1, y2, m2, d2)

        delta = abs((dt2-dt1).days)
        result.set(f"{delta} 天")
    except Exception as e:
        messagebox.showerror("错误", str(e))

root = tk.Tk()
root.title("日期天数计算器")

var1 = tk.IntVar(); var2 = tk.IntVar()
result = tk.StringVar()

for idx,(y,m,d,v,text) in enumerate([
    (tk.StringVar(),tk.StringVar(),tk.StringVar(),var1,"起始日期"),
    (tk.StringVar(),tk.StringVar(),tk.StringVar(),var2,"结束日期")
]):
    frame = ttk.LabelFrame(root, text=text)
    frame.grid(row=idx, column=0, padx=10, pady=10)
    ttk.Checkbutton(frame, text="农历", variable=v).grid(row=0,column=0)
    ttk.Entry(frame, width=6,textvariable=y).grid(row=0,column=1); ttk.Label(frame,text="年").grid(row=0,column=2)
    ttk.Entry(frame, width=4,textvariable=m).grid(row=0,column=3); ttk.Label(frame,text="月").grid(row=0,column=4)
    ttk.Entry(frame, width=4,textvariable=d).grid(row=0,column=5); ttk.Label(frame,text="日").grid(row=0,column=6)
    if idx==0:
        year1,month1,day1=y,m,d
    else:
        year2,month2,day2=y,m,d

ttk.Button(root,text="计算",command=calc).grid(row=2,column=0,pady=5)
ttk.Label(root,textvariable=result,font=("Arial",16)).grid(row=3,column=0,pady=10)
root.mainloop()
