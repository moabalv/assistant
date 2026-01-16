import streamlit as st
from agent import get_agent
from langchain_core.messages import ToolMessage, AIMessage, HumanMessage

@st.cache_resource
def start_agent():
    return get_agent()

agent = start_agent()

st.set_page_config(page_title="Personal Assistant")
st.title("Personal Assistant")

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    if msg["role"] == "tool":
        with st.chat_message("assistant", avatar="🛠️"):
             with st.expander(f"Tool Result: {msg.get('name', 'Unknown')}"):
                st.code(msg["content"])
    else:
        st.chat_message(msg["role"]).write(msg["content"])

user_input = st.chat_input("Ask something...")

if user_input:
    st.chat_message("user").write(user_input)
    st.session_state.messages.append({"role": "user", "content": user_input})


    langchain_history = []
    for msg in st.session_state.messages:
        if msg["role"] == "user":
            langchain_history.append(HumanMessage(content=msg["content"]))
        elif msg["role"] == "assistant":
            langchain_history.append(AIMessage(content=msg["content"]))
        elif msg["role"] == "tool":
             langchain_history.append(ToolMessage(content=msg["content"], tool_call_id=msg["id"], name=msg["name"]))

    with st.spinner("Thinking..."):
        try:
            response = agent.invoke({
                "messages": langchain_history
            })
            
            new_messages = response["messages"][len(langchain_history):]

            for msg in new_messages:
                if isinstance(msg, ToolMessage):
                    with st.chat_message("assistant", avatar="🛠️"):
                        with st.expander(f"Calling Tool: {msg.name}"):
                            st.code(msg.content)
                    
    
                    st.session_state.messages.append({
                        "role": "tool", 
                        "content": msg.content,
                        "name": msg.name,
                        "id": msg.tool_call_id 
                    })

                elif isinstance(msg, AIMessage):
                    with st.chat_message("assistant"):
                        st.write(msg.content)

                        st.session_state.messages.append({
                            "role": "assistant", 
                            "content": msg.content
                        })

        except Exception as e:
            st.error(f"An error occurred: {e}")