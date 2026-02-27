from tkinter import *
import time 

root=Tk()
root.geometry("360x420")
root.resizable(False,False)
root.title("Quiz App")

time_left=30
score=0
q_num=0

qustion=[
    {
        "q": "Python ka creator kaun hai?",
        "options": ["Guido van Rossum", "Elon Musk", "Bill Gates", "Mark Zuckerberg"],
        "answer": "Guido van Rossum"
    },
    {
        "q": "Python file ka extension kya hota hai?",
        "options": [".java", ".py", ".cpp", ".html"],
        "answer": ".py"
    },
    {
        "q": "Python kis year launch hua?",
        "options": ["1985", "1991", "2000", "2010"],
        "answer": "1991"
    }
]

Label(root,text=("Quiz App"),font=(20)).pack(pady=5)

qustion_label=Label(root,text="",font=(10),wraplength=400)
qustion_label.pack(padx=10)
var=StringVar()
redio_button=[]
for x in range(4):
    rb=Radiobutton(root,text="",variable=var,font=(10))
    rb.pack(anchor='w')
    redio_button.append(rb)
time_label=Label(root,text="Time:30s",font=(10),justify=CENTER)
time_label.pack(pady=10)
def qustion_show():
    global time_left
    var.set(None)
    qus=qustion[q_num]
    qustion_label.config(text=qus["q"],)
    for i , opt in enumerate(qus["options"]):
        redio_button[i].config(text=opt,value=opt)
        
    time_left=30
    time_update()


def time_update():
    global time_left
    if time_left >0:
        time_label.config(text=f'Time:{time_left}')
        time_left-=1
        root.after(1000,time_update)
    else:
        next_qustion()

def next_qustion():
    global q_num,score
    if q_num<len(qustion):
        if var.get()==qustion[q_num]["answer"]:
            score+=1
    q_num+=1

    if q_num<len(qustion):
       qustion_show() 
    else:
        show_result()
def show_result():
    for wight in root.winfo_children():
        wight.destroy()
    Label(root,text=f'Socre{score}/{len(qustion)}',font=(14)).pack(pady=5)
    Label(root,text="Quiz Finished" ,font=(14)).pack(pady=5)
Button(root,text="Next",command=next_qustion).pack()

qustion_show()
root.mainloop()
