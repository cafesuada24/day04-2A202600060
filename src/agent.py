from typing import Annotated, TypedDict

from dotenv import load_dotenv
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.graph import StateGraph
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode, tools_condition
from rich.console import Console
from rich.markdown import Markdown

from tools import calculate_budget, search_flights, search_hotels

load_dotenv()

with open('src/prompts/v1/system_prompt.txt') as f:
    SYSTEM_PROMPT = f.read()


class AgentState(TypedDict):
    messages: Annotated[list, add_messages]


tools_list = [search_flights, search_hotels, calculate_budget]
llm = ChatGoogleGenerativeAI(model='gemini-3.1-flash-lite-preview')
llm_with_tools = llm.bind_tools(tools_list)


def agent_node(state: AgentState) -> ...:
    messages = state['messages']
    if not isinstance(messages[0], SystemMessage):
        messages = [SystemMessage(content=SYSTEM_PROMPT)] + messages

    response = llm_with_tools.invoke(messages)

    if response.tool_calls:
        for tc in response.tool_calls:
            print(f'Calling tool: {tc["name"]}({tc["args"]})')
    else:
        print('Direct answer')

    return {'messages': [response]}


def should_continue(state: AgentState) -> str:
    last_message = state['messages'][-1]
    if last_message.tool_calls:
        return 'tools'
    return 'end'


builder = StateGraph(AgentState)
builder.add_node('agent', agent_node)
builder.set_entry_point('agent')

tool_node = ToolNode(tools_list)
builder.add_node('tools', tool_node)

builder.add_conditional_edges(
    'agent',
    tools_condition,
)
builder.add_edge('tools', 'agent')


graph = builder.compile()


def main() -> None:
    print('=' * 60)
    print('TravelBuddy - Tro ly du lich thong minh')

    print(graph.get_graph().draw_ascii())

    console = Console()
    while True:
        user_input = input('\nBạn: ').strip()
        if user_input.lower() in ('quit', 'exit', 'q'):
            break
        print('\nTravelBuddy đang suy nghĩ...')
        result = graph.invoke({'messages': [HumanMessage(content=user_input)]})
        final = result['messages'][-1]
        print('\nTravelBuddy:\n')
        console.print(Markdown(final.content[-1]["text"]))


if __name__ == '__main__':
    main()
