from graph.state import ResearchState
from tools.search import search_in_tavily
from langchain_google_genai import ChatGoogleGenerativeAI
from graph.schemas import AnalysisOutput


def node_research(state: ResearchState) -> dict:
    """
    Searches for relevant information using Tavily.
    If coming from a loop (subjects_missing exists), searches specifically for that.
    If it's the first pass, searches based on the original question.
    """
    try_now = state.get("search_try", 0) + 1

    subject_missing = state.get("subjects_missing", [])

    if subject_missing:
        query = " ".join(subject_missing)
    else:
        query = state["user_question"]

    print(f"[Research] try #{try_now} - finding: {query}")

    now_results = search_in_tavily(query)

    return {
        "search_results": now_results,
        "search_try": try_now
    }



llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash", temperature=0)


def format_search_results(results: list) -> str:
    """
    Converts the list of search results into readable text
    to include in the LLM prompt.
    """
    text = ""
    for i, item in enumerate(results, start=1):
        text += f"\n[Source {i}] {item['title']}\n"
        text += f"URL: {item['url']}\n"
        text += f"Content: {item['content']}\n"
    return text


def node_analyst(state: ResearchState) -> dict:
    """
    Analyzes the accumulated search results and decides whether they are
    sufficient to answer the user's question.
    """
    question = state["user_question"]
    results_text = format_search_results(state["search_results"])

    prompt = f"""You are an expert research analyst.

User question: {question}

Information found so far:
{results_text}

Analyze this information and respond with:
1. An analysis/synthesis that compares and organizes the relevant information to answer the question.
2. Whether this information is sufficient to give a complete, well-supported answer.
3. If it is NOT sufficient, which specific topics still need to be researched (be concrete, not generic).
"""

    llm_structured = llm.with_structured_output(AnalysisOutput)
    result = llm_structured.invoke(prompt)

    print(f"[Analyst] sufficient_information: {result.sufficient_information}")
    if not result.sufficient_information:
        print(f"[Analyst] subjects_missing: {result.subjects_missing}")

    return {
        "analysis": result.analysis,
        "sufficient_information": result.sufficient_information,
        "subjects_missing": result.subjects_missing
    }


def node_writer(state: ResearchState) -> dict:
    """
    Generates the final Markdown report using the analysis and sources.
    """
    question = state["user_question"]
    analysis = state["analysis"]
    results = state["search_results"]

    sources_list = "\n".join(
        f"- [{item['title']}]({item['url']})" for item in results
    )

    prompt = f"""You are a professional technical writer.

Write a well-structured Markdown report answering this question:
{question}

Use this analysis as the main content, expanding it slightly with clear structure (headers, bullet points where useful):
{analysis}

At the end, include a "Sources" section listing these references:
{sources_list}

Output ONLY the Markdown content, no extra commentary before or after.
"""

    response = llm.invoke(prompt)

    # Normalize: response.content can be a plain string OR a list of content blocks,
    # depending on the model. Extract the text either way.
    if isinstance(response.content, str):
        report_text = response.content
    else:
        report_text = "".join(
            block.get("text", "") for block in response.content if isinstance(block, dict)
        )

    print("[Writer] Report generated")

    return {
        "summary_information": report_text
    }