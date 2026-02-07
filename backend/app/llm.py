"""LLM integration with Groq API."""

import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

# Initialize Groq client
api_key = os.getenv("GROQ_API_KEY")
client = Groq(api_key=api_key) if api_key else None


def generate_analysis_with_llm(analysis_data: dict, context: str = "") -> str:
    """Generate enhanced analysis using Groq LLM."""
    if not client or not api_key:
        return "Market shows technical indicators with mixed signals. Technical indicators show: SMA confirms trend, RSI indicates momentum levels. Recommend monitoring key support/resistance levels and managing risk accordingly."
    
    try:
        prompt = f"""Based on the following trading analysis data and context, provide a concise professional summary:

Analysis Data:
{str(analysis_data)}

Context:
{context}

Provide actionable insights and recommendations."""

        response = client.chat.completions.create(
            model="groq/compound",
            messages=[
                {"role": "system", "content": "You are an expert trading analyst. Provide clear, actionable insights."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=500,
            temperature=0.7
        )
        
        return response.choices[0].message.content
    except Exception as e:
        return f"LLM generation error: {str(e)}"


def generate_content_with_llm(market_context: str, tone: str = "professional", platform: str = "twitter") -> str:
    """Generate social media content using Groq LLM."""
    if not client or not api_key:
        context_preview = market_context[:100]
        return f"Trading update: {context_preview}. Stay disciplined with risk management. #Trading #Markets"
    
    try:
        platform_guidelines = {
            "twitter": "Keep it under 280 characters, use relevant hashtags",
            "linkedin": "Professional tone, 2-3 sentences, relevant to trading community",
            "instagram": "Engaging, motivational, emoji use acceptable"
        }
        
        guidelines = platform_guidelines.get(platform, platform_guidelines["twitter"])
        
        prompt = f"""Generate a {tone} social media post about: {market_context}

Platform: {platform}
Guidelines: {guidelines}

Provide only the post content without additional commentary."""

        response = client.chat.completions.create(
            model="groq/compound",
            messages=[
                {"role": "system", "content": "You are a social media expert specializing in trading and finance content."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=300,
            temperature=0.8
        )
        
        return response.choices[0].message.content
    except Exception as e:
        return f"Content generation error: {str(e)}"


def generate_behavioral_recommendation(win_rate: float, avg_win: float, avg_loss: float, trades_per_week: int, holding_time_avg_hours: float) -> str:
    """Generate personalized trading recommendations based on trader metrics using Groq LLM."""
    if not client or not api_key:
        return "Maintain consistent trading discipline and focus on risk management strategies."
    
    try:
        prompt = f"""Based on the following trader metrics, provide personalized trading recommendations:

- Win Rate: {win_rate * 100:.2f}%
- Average Win: ${avg_win:.2f}
- Average Loss: ${avg_loss:.2f}
- Trades Per Week: {trades_per_week}
- Average Holding Time: {holding_time_avg_hours:.1f} hours

Provide specific, actionable recommendations to improve trading performance. Be concise and focus on the most impactful areas."""
        
        response = client.chat.completions.create(
            model="groq/compound",
            messages=[
                {"role": "system", "content": "You are an expert trading coach providing personalized recommendations based on trader metrics. Provide actionable, specific advice."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=400,
            temperature=0.7
        )
        
        return response.choices[0].message.content
    except Exception as e:
        return "Review risk management practices and maintain trading discipline with position sizing."


def answer_rag_query(query: str, context_documents: list) -> str:
    """Use LLM to answer a query based on RAG context documents."""
    if not client or not api_key:
        return "LLM not available. Please set GROQ_API_KEY."
    
    try:
        # Format context documents
        context_text = "\n\n".join([
            f"Document: {doc.get('source', 'Unknown')}\nContent: {doc.get('content', '')[:500]}"
            for doc in context_documents
        ])
        
        prompt = f"""Based on the following documents, answer this question: {query}

Documents:
{context_text}

Provide a helpful, accurate answer based on the documents provided."""

        response = client.chat.completions.create(
            model="groq/compound",
            messages=[
                {"role": "system", "content": "You are a helpful trading analyst assistant. Answer questions based on the provided documents. Provide clear, well-organized answers with proper formatting:\n- Use plain text with clear paragraphs\n- For lists, use simple bullet points (•) or numbers\n- Avoid excessive markdown, special Unicode characters, and LaTeX math notation\n- Keep sentences concise and readable\n- Include headers where appropriate using simple formatting\n- No pipes (|) for tables - use line breaks instead\n- Focus on clarity and readability over complex formatting"},
                {"role": "user", "content": prompt}
            ],
            max_tokens=500,
            temperature=0.7
        )
        
        return response.choices[0].message.content
    except Exception as e:
        return f"RAG query error: {str(e)}"
