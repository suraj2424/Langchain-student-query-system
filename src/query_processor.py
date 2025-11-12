"""
AI-powered natural language query processor using LangChain
Supports multiple LLM providers: OpenAI, Google Gemini, and Ollama (local)
"""
import pandas as pd
from langchain_experimental.agents.agent_toolkits import create_pandas_dataframe_agent
from typing import Dict, Optional
import os


class QueryProcessor:
    def __init__(self, provider: str = "gemini", api_key: Optional[str] = None, model: Optional[str] = None):
        """
        Initialize the query processor with specified LLM provider
        
        Args:
            provider: LLM provider - "gemini" or "openai"
            api_key: API key (required)
            model: Model name (optional, uses defaults)
        """
        self.provider = provider.lower()
        self.api_key = api_key
        
        if self.provider == "openai":
            self.llm = self._init_openai(model or "gpt-3.5-turbo")
        elif self.provider == "gemini":
            self.llm = self._init_gemini(model or "gemini-2.5-flash")
        else:
            raise ValueError(f"Unsupported provider: {provider}. Use 'gemini' or 'openai'")
    
    def _init_openai(self, model: str):
        """Initialize OpenAI (Paid)"""
        from langchain_openai import ChatOpenAI
        
        api_key = self.api_key or os.getenv("OPENAI_API_KEY")
        if not api_key:
            raise ValueError("OpenAI API key is required. Set OPENAI_API_KEY or pass api_key parameter.")
        
        return ChatOpenAI(
            temperature=0,
            model=model,
            openai_api_key=api_key
        )
    
    def _init_gemini(self, model: str):
        """Initialize Google Gemini (Free tier available)"""
        try:
            from langchain_google_genai import ChatGoogleGenerativeAI
        except ImportError:
            raise ImportError(
                "Google Gemini support requires langchain-google-genai. "
                "Install it with: pip install langchain-google-genai"
            )
        
        api_key = self.api_key or os.getenv("GOOGLE_API_KEY")
        if not api_key:
            raise ValueError(
                "Google API key is required. Get free key at: https://aistudio.google.com/app/apikey\n"
                "Then set GOOGLE_API_KEY or pass api_key parameter."
            )
        
        return ChatGoogleGenerativeAI(
            model=model,
            google_api_key=api_key,
            temperature=0,
            convert_system_message_to_human=True
        )
    

    
    def process_query(self, query: str, df: pd.DataFrame, admin_context: Dict) -> str:
        """Process natural language query and return results"""
        
        # Create pandas agent
        agent = create_pandas_dataframe_agent(
            self.llm,
            df,
            verbose=False,  # Disable verbose to clean output
            allow_dangerous_code=True,
            agent_type="openai-functions",
            return_intermediate_steps=False
        )
        
        # Add context to the query
        enhanced_query = self._enhance_query(query, admin_context)
        
        try:
            result = agent.run(enhanced_query)
            # Clean up the result - remove extra metadata and formatting
            result = self._clean_response(result)
            return result
        except Exception as e:
            return f"Error processing query: {str(e)}"
    
    def _clean_response(self, response) -> str:
        """Clean up the AI response to remove extra formatting"""
        import re
        
        # Handle list responses (Gemini sometimes returns list format)
        if isinstance(response, list):
            # Extract text from list of dicts
            text_parts = []
            for item in response:
                if isinstance(item, dict) and 'text' in item:
                    text_parts.append(item['text'])
                elif isinstance(item, str):
                    text_parts.append(item)
            response = ' '.join(text_parts)
        
        # Convert to string if not already
        response = str(response)
        
        # Remove the list/dict wrapper if present
        if response.startswith('[{'):
            # Try to extract the actual text content using multiple patterns
            # Pattern 1: Look for 'text': 'content'
            match = re.search(r"'text':\s*'([^']*(?:''[^']*)*)'", response)
            if match:
                response = match.group(1).replace("\\'", "'")
            else:
                # Pattern 2: Look for "text": "content"
                match = re.search(r'"text":\s*"([^"]*)"', response)
                if match:
                    response = match.group(1)
        
        # Clean up markdown table formatting for better display
        response = response.strip()
        
        # Replace escaped newlines with actual newlines
        response = response.replace('\\n', '\n')
        
        # Remove extra metadata/signature info
        if "'extras':" in response or "'signature':" in response:
            # Extract just the text before extras
            parts = response.split("'extras':")
            if len(parts) > 1:
                response = parts[0].strip()
                # Remove trailing comma, quotes, and brackets
                response = response.rstrip("', ]}")
                # Remove leading list/dict markers
                response = response.lstrip("[{")
                # Try to extract text field again
                if "'text':" in response:
                    match = re.search(r"'text':\s*'([^']+)'", response)
                    if match:
                        response = match.group(1)
        
        # If response is still wrapped in quotes or brackets, clean it
        response = response.strip("'\"[]{}").strip()
        
        # Replace escaped newlines one more time
        response = response.replace('\\n', '\n')
        
        return response
    
    def _enhance_query(self, query: str, admin_context: Dict) -> str:
        """Enhance query with context and instructions"""
        from datetime import datetime
        
        # Get current date dynamically
        current_date = datetime.now().strftime("%Y-%m-%d")
        
        context_info = f"""
You are analyzing student data for {admin_context['admin_name']}.
Access scope: Grade {admin_context['grade'] or 'All'}, Class {admin_context['class'] or 'All'}, Region {admin_context['region']}.

The dataframe has these columns:
- student_id, student_name, grade, class, region
- homework_submitted (boolean), homework_date
- quiz_score (0-100), quiz_date
- upcoming_quiz (date), quiz_topic

Current date: {current_date}

User query: {query}

IMPORTANT: Provide a clear, simple text answer. Format your response as:
- Use bullet points (- or •) for lists
- Include student names and relevant details (scores, IDs, etc.)
- Keep it concise and readable
- Do NOT use markdown tables
- Just provide the answer in plain text format
- ALWAYS provide an answer, even if it's just one student

Example formats:
"The following students haven't submitted homework:
• Priya Patel (ID: S002)
• Ananya Singh (ID: S004)"

"Students who scored above 85:
• Priya Patel - Score: 92
• Ananya Singh - Score: 88
• Saanvi Desai - Score: 94"
"""
        return context_info
