"""
Admin Panel - AI-Powered Query Interface
Streamlit app for natural language querying with role-based access
"""
import streamlit as st
import pandas as pd
import os
from src.data_access import DataAccess
from src.query_processor import QueryProcessor


# Page config
st.set_page_config(
    page_title="Admin Panel",
    page_icon="📚",
    layout="wide"
)

# Initialize session state
if 'data_access' not in st.session_state:
    st.session_state.data_access = DataAccess()

if 'query_history' not in st.session_state:
    st.session_state.query_history = []


def main():
    st.title("📚 Admin Panel")
    st.subheader("AI-Powered Natural Language Query System")
    
    # Sidebar for admin selection and API key
    with st.sidebar:
        st.header("Admin Login")
        
        # Get list of admins
        admins = st.session_state.data_access.admins_df
        admin_options = {
            f"{row['admin_name']} ({row['role']})": row['admin_id'] 
            for _, row in admins.iterrows()
        }
        
        selected_admin_name = st.selectbox(
            "Select Admin",
            options=list(admin_options.keys())
        )
        
        admin_id = admin_options[selected_admin_name]
        admin_context = st.session_state.data_access.get_admin_context(admin_id)
        
        # Display admin context
        st.info(f"""
        **Access Scope:**
        - Region: {admin_context['region']}
        - Grade: {admin_context['grade'] or 'All'}
        - Class: {admin_context['class'] or 'All'}
        """)
        
        # LLM Provider Selection
        st.header("AI Configuration")
        
        provider = st.selectbox(
            "Select LLM Provider",
            options=["Google Gemini (Free)", "OpenAI (Paid)"],
            help="Choose your AI provider"
        )
        
        # Map display names to provider codes
        provider_map = {
            "Google Gemini (Free)": "gemini",
            "OpenAI (Paid)": "openai"
        }
        selected_provider = provider_map[provider]
        
        # API Key input
        api_key = None
        if selected_provider == "openai":
            api_key = st.text_input(
                "OpenAI API Key",
                type="password",
                value=os.getenv("OPENAI_API_KEY", ""),
                help="Enter your OpenAI API key"
            )
            if api_key:
                os.environ["OPENAI_API_KEY"] = api_key
        
        elif selected_provider == "gemini":
            api_key = st.text_input(
                "Google API Key",
                type="password",
                value=os.getenv("GOOGLE_API_KEY", ""),
                help="Get free key at: https://aistudio.google.com/app/apikey"
            )
            if api_key:
                os.environ["GOOGLE_API_KEY"] = api_key
            
            st.success("🎉 Using Gemini 2.5 Flash - Latest & FREE!")
        
        st.divider()
        
        # Example queries
        st.header("Example Queries")
        st.markdown("""
        Try these questions:
        - Which students haven't submitted their homework yet?
        - Show me students who scored above 85
        - What's the average quiz score?
        - List all upcoming quizzes
        - Who has pending homework?
        """)
    
    # Main content area
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.header("Ask a Question")
        
        # Query input
        query = st.text_area(
            "Enter your question in plain English:",
            height=100,
            placeholder="e.g., Which students haven't submitted their homework yet?"
        )
        
        col_btn1, col_btn2 = st.columns([1, 4])
        with col_btn1:
            submit_button = st.button("🔍 Search", type="primary", use_container_width=True)
        with col_btn2:
            clear_button = st.button("🗑️ Clear History", use_container_width=True)
        
        if clear_button:
            st.session_state.query_history = []
            st.rerun()
        
        # Process query
        if submit_button and query:
            # Check if API key is provided
            if not api_key:
                st.error(f"⚠️ Please enter your {provider} API key in the sidebar")
            else:
                with st.spinner("Processing your query..."):
                    try:
                        # Get accessible data
                        accessible_data = st.session_state.data_access.get_accessible_data(admin_id)
                        
                        if accessible_data.empty:
                            st.warning("No data accessible with your current permissions")
                        else:
                            # Process query with selected provider
                            processor = QueryProcessor(
                                provider=selected_provider,
                                api_key=api_key
                            )
                            result = processor.process_query(query, accessible_data, admin_context)
                            
                            # Additional cleanup for display
                            result = result.strip()
                            
                            # Remove any remaining list/dict artifacts
                            if result.startswith('[{') or result.startswith('{'):
                                # Try to extract readable content
                                import re
                                text_match = re.search(r"'text':\s*'([^']+)'", result)
                                if text_match:
                                    result = text_match.group(1).replace('\\n', '\n')
                            
                            # Store in history
                            st.session_state.query_history.append({
                                'query': query,
                                'result': result,
                                'admin': admin_context['admin_name'],
                                'provider': provider
                            })
                            
                            # Display result
                            st.success(f"✅ Query processed successfully!")
                            st.markdown("### Result:")
                            st.markdown(result)
                    
                    except Exception as e:
                        st.error(f"Error: {str(e)}")
        
        # Display query history
        if st.session_state.query_history:
            st.divider()
            st.header("Query History")
            
            for i, item in enumerate(reversed(st.session_state.query_history[-5:])):
                with st.expander(f"Query {len(st.session_state.query_history) - i}: {item['query'][:50]}..."):
                    st.markdown(f"**Admin:** {item['admin']}")
                    st.markdown(f"**Provider:** {item.get('provider', 'OpenAI')}")
                    st.markdown(f"**Question:** {item['query']}")
                    st.markdown(f"**Answer:** {item['result']}")
    
    with col2:
        st.header("Accessible Data")
        
        # Show accessible data preview
        accessible_data = st.session_state.data_access.get_accessible_data(admin_id)
        
        st.metric("Total Students", len(accessible_data))
        
        if not accessible_data.empty:
            # Quick stats
            homework_pending = len(accessible_data[accessible_data['homework_submitted'] == False])
            avg_score = accessible_data['quiz_score'].mean()
            
            col_stat1, col_stat2 = st.columns(2)
            with col_stat1:
                st.metric("Homework Pending", homework_pending)
            with col_stat2:
                st.metric("Avg Quiz Score", f"{avg_score:.1f}")
            
            # Data preview
            st.subheader("Data Preview")
            st.dataframe(
                accessible_data[['student_name', 'grade', 'class', 'homework_submitted', 'quiz_score', 'upcoming_quiz', 'quiz_topic']],
                use_container_width=True,
                height=400
            )


if __name__ == "__main__":
    main()
