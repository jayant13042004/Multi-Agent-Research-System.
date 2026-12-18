from tools_and_agents.agents import build_search_agent, build_reader_agent, writer_chain, critic_chain
from rich import print

def run_research_pipeline(topic: str) -> dict:
    state = {}
    
    # search agent
    print("\n" + "="*80)
    print("Step 1: Search agent is working .....")
    print("="*80)
    
    search_agent = build_search_agent()
    search_result = search_agent.invoke({
        "messages": [("user", f"Find recent, reliable and detailed information about: {topic}")]
    })
    state["search_results"] = search_result["messages"][-1].content
    
    print("\n Search result: ", state["search_results"])
    
    # reader agent
    print("\n" + "="*80)
    print("step 2: Reader agent is scraping top resources .....")
    print("="*80)
    
    reader_agent = build_reader_agent()
    reader_result = reader_agent.invoke({
        "messages": [
            ("user",
             f"""
             Based on the following search results about {topic},
             pick the most relevant URLs and scrape them for deeper content. \n\n
             Search Results: \n{state['search_results'][:800]}
             """)
        ]
    })
    
    state['scraped_content'] = reader_result['messages'][-1].content
    
    print("\nScrapped content: \n", state['scraped_content'])
    
    # writer chain
    print("\n" + "="*80)
    print("step 3: Writer is drafting the report .....")
    print("="*80)
    
    research_combined = (
        f"SEARCH RESULTS : \n {state['search_results']} \n\n"
        f"DETAILED SCRAPED CONTENT : \n {state['scraped_content']}"
    )

    state["report"] = writer_chain.invoke({
        "topic" : topic,
        "research" : research_combined
    })
    
    print("\n Final Report\n", state["report"])
    
    # critic chain
    print("\n" + "="*80)
    print("step 4: Critic is analysing the report .....")
    print("="*80)
    
    state["feedback"] = critic_chain.invoke({
        "report":state['report']
    })

    print("\n critic report \n", state['feedback'])

    return state


if __name__ == "__main__":
    topic = input("Enter a research topic: ")
    run_research_pipeline(topic)
    