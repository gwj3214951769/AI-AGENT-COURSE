
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage, ToolMessage
from langchain_core.prompts import (
    ChatPromptTemplate,
    SystemMessagePromptTemplate,
    HumanMessagePromptTemplate,
)

def run_prompt_template():
    # 这两个类只是普通消息，它们的 content 就是一个普通字符串，LangChain 不会对它做变量解析。所以 {role_name}、{question} 会被当成字面量文本原样保留，invoke({...}) 传进去的变量自然"没被赋上"。
    # prompt_template = ChatPromptTemplate.from_messages([
    #     SystemMessage(content="你是一个专业的{role_name}课程助手，你需要回答用户的问题"),
    #     HumanMessage(content="{question}")
    # ])
    
    # 消息模板，可注入变量
    prompt_template = ChatPromptTemplate.from_messages([
        SystemMessagePromptTemplate.from_template(
            "你是一个专业的{role_name}课程助手，你需要回答用户的问题"
        ),
        HumanMessagePromptTemplate.from_template("{question}"),
    ])
    
    # tuple 形式下，LangChain 会自动创建 SystemMessagePromptTemplate 和 HumanMessagePromptTemplate，变量才能被识别
    # prompt_template = ChatPromptTemplate.from_messages([
    #     ("system", "你是一个专业的{role_name}课程助手，你需要回答用户的问题"),
    #     ("human", "请用一句话解释：{question}")
    # ])
    
    res = prompt_template.invoke({
        "role_name": "Langchain",
        "question": "什么是Langchain",
    })
    print(type(res))  # <class 'langchain_core.prompt_values.ChatPromptValue'>
    print("messages:")
    print(res)
    for msg in res.messages:
        print(msg.type, ":", msg.content)
        """ 
        system : 你是一个专业的Langchain课程助手，你需要回答用户的问题
        human : 请用一句话解释：什么是Langchain
        """

if __name__ == "__main__":
    run_prompt_template()