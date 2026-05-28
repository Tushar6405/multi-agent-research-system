from agents import writer_chain, critic_chain
from tools import web_search, scrape_url
import re

def run_research_pipeline(topic: str) -> dict:

    state = {}

    # Step 1 - Direct Tavily search
    print("\n" + " =" * 50)
    print("step 1 - search agent is working ...")
    print("=" * 50)

    state["search_results"] = web_search.invoke({"query": topic})
    print("\n search result ", state['search_results'])

    # Step 2 - Extract URL and scrape directly
    print("\n" + " =" * 50)
    print("step 2 - Reader agent is scraping top resources ...")
    print("=" * 50)

    urls = re.findall(r'URL:\s*(https?://\S+)', state['search_results'])
    state['scraped_content'] = "No content scraped."
    for url in urls:
        result = scrape_url.invoke({"url": url})
        if "Could not scrape" not in result and len(result) > 200 and "access issue" not in result:
            state['scraped_content'] = result
            break

    print("\nscraped content: \n", state['scraped_content'])

    # Step 3 - Writer chain
    print("\n" + " =" * 50)
    print("step 3 - Writer is drafting the report ...")
    print("=" * 50)

    research_combined = (
        f"SEARCH RESULTS : \n {state['search_results']} \n\n"
        f"DETAILED SCRAPED CONTENT : \n {state['scraped_content']}"
    )

    state["report"] = writer_chain.invoke({
        "topic": topic,
        "research": research_combined
    })

    print("\n Final Report\n", state['report'])

    # Step 4 - Critic chain
    print("\n" + " =" * 50)
    print("step 4 - critic is reviewing the report ")
    print("=" * 50)

    state["feedback"] = critic_chain.invoke({
        "report": state['report']
    })

    print("\n critic report \n", state['feedback'])

    return state


if __name__ == "__main__":
    topic = input("\n Enter a research topic : ")
    run_research_pipeline(topic)