class student:
     def __init__(self,name):
        self.name=name
        self.age=0
     print("constructor")

     def display(self):
        print(self.name)
        st.age=101

st=student("jspm")
print("object is created",st.name,"this is age=",st.age)
st.display()