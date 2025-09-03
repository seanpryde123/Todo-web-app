import streamlit as st
import functions

todos = functions.get_todos()

def add_todo():
    todo = st.session_state["new_task"]
    todos.append(todo)
    functions.write_todos(todos)


st.title("My todo app")
st.subheader("you can manage your tasks below")
st.write("This app is to increase productivity")

for index, todo in enumerate(todos):
    checkbox = st.checkbox(todo, key=todo)
    if checkbox:
        todos.pop(index)
        functions.write_todos(todos)
        del st.session_state[todo]
        st.rerun()

st.text_input(label=" ", placeholder="Enter task here",
              on_change = add_todo, key="new_task")