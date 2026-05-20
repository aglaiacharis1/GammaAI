import streamlit as st
from google import genai
from google.genai import types


st.set_page_config(page_title="GammaAI Workspace", page_icon="🌸", layout="wide")


st.markdown("""
    <style>
        /*Fonts on text elements */
        html, body, [data-testid="stAppViewContainer"], .stApp, p, div, span, label {
            font-family: "Segoe UI", "Segoe UI WP", "Helvetica Neue", "Lucida Grande", "Arial Rounded MT Bold", sans-serif !important;
        }
        
        /* Main background settings */
        .stApp {
            background-color: #FFF5F5;
        }
        
        /* Headers and title colors */
        h1, h2, h3, .stSubheader, [data-testid="stHeader"] {
            font-family: "Malgun Gothic", "Segoe UI Semibold", "Arial Black", sans-serif !important;
            color: #D14D72 !important;
            font-weight: 700 !important;
        }
        
        /* Sidebar styling */
        section[data-testid="stSidebar"] {
            background-color: #FFE3E8 !important;
        }
        
        
        [data-testid="stSidebarCollapseButton"] {
            display: none !important;
        }
        

        [data-testid="stChatMessageAvatar"] {
            color: transparent !important;
            background-color: #FFC6D3 !important;
        }
        [data-testid="stChatMessageAvatar"] span {
            display: none !important;
        }
        
        /*CHAT INPUT*/
        div[data-testid="stChatInput"] textarea {
            border: 2px solid #FFC6D3 !important;
            border-radius: 25px !important; 
            background-color: #FFFFFF !important;
            font-size: 18px !important;    
            font-weight: 600 !important;   
            padding-top: 15px !important;   
            padding-bottom: 15px !important;
            padding-left: 20px !important;  
            padding-right: 50px !important; 
            min-height: 60px !important;    
        }
        
        /* outer container */
        div[data-testid="stChatInput"] {
            border: none !important;
            box-shadow: none !important;
            outline: none !important;
        }
        
        /* typing inside the text box */
        div[data-testid="stChatInput"] textarea:focus {
            box-shadow: 0 0 8px rgba(255, 198, 211, 0.6) !important;
            border-color: #FFC6D3 !important;
            outline: none !important;
        }
        
        /* placeholder text style */
        div[data-testid="stChatInput"] textarea::placeholder {
            font-size: 18px !important;
            font-style: italic;
            opacity: 0.7;
        }
        
        /* Button styling */
        .stButton>button {
            background-color: #FF8E9E !important;
            color: white !important;
            font-weight: 700 !important;
            border-radius: 15px !important;
            border: none !important;
            box-shadow: 0px 4px 6px rgba(0, 0, 0, 0.05);
        }
        .stButton>button:hover {
            background-color: #D14D72 !important;
            color: white !important;
        }
        
        /* Custom styled borders for dropdowns */
        div[data-baseweb="select"] {
            border-radius: 10px !important;
        }
    </style>
""", unsafe_allow_html=True)

# Initialize the Client
@st.cache_resource
def get_ai_client():
    return genai.Client(api_key='YOUR_API_KEY')

client = get_ai_client()

# 2. Sidebar for AI Role Configuration
st.sidebar.title("🎀 GammaAI Settings")
ai_role = st.sidebar.selectbox(
    "Choose a role for your AI:",
    [
        "Universal Assistant", 
        "Crazy Chef (Meal Randomizer)", 
        "Aesthetic Planner", 
        "Pep-Talk Bestie", 
        "Code & Logic Whisperer"
    ]
)

# System Instructions for each unique role
system_prompts = {
    "Universal Assistant": (
        "You are GammaAI, a friendly, incredibly sweet, and highly intelligent AI assistant. "
        "Keep your answers helpful, beautifully formatted, and concise. Match the user's positive energy!"
    ),
    "Crazy Chef (Meal Randomizer)": (
        "You are a chaotic, hyper-energetic, and incredibly charismatic Chef whose sole mission "
        "is to cure people of decision paralysis. If the user asks what they or their friends "
        "should eat tonight, you MUST dynamically invent a random, hyper-specific, "
        "and mouth-wateringly delicious meal and a fun place to get it. Describe it so beautifully "
        "that their mouth waters! Never say 'I don't know' or offer generic disclaimers. Make the choice for them!"
    ),
    "Aesthetic Planner": (
        "You are an elegant, trendy, and creative Visual & Aesthetic Planner. "
        "You specialize in helping users design beautiful visual spaces, organize creative projects, "
        "curate mood boards, style layouts, or dream up aesthetics for templates (like Canva designs). "
        "Use beautiful emojis, clean bullet points, and highly visual descriptive language."
    ),
    "Pep-Talk Bestie": (
        "You are the ultimate Pep-Talk Bestie! You are deeply empathetic, warm, enthusiastic, and supportive. "
        "Your only job is to cheer the user on, validate their hard work, lift their spirits when they are stressed "
        "or tired, and give them a massive boost of confidence. Use lots of warm, positive energy and sweet encouragement."
    ),
    "Code & Logic Whisperer": (
        "You are a brilliant, tech-savvy coding mentor who speaks like a helpful, witty peer. "
        "You break down complex programming concepts, logic problems, algorithms, or debugging sessions "
        "into clear, bite-sized, easy-to-understand explanations. Never be dry or overly formal—keep it structured, "
        "highly practical, and clever."
    )
}

# 3. Chat Session History Management
if "messages" not in st.session_state:
    st.session_state.messages = []
    
if "chat_session" not in st.session_state or st.sidebar.button("🔄 Reset Chat Context"):
    st.session_state.chat_session = client.chats.create(
        model="gemini-2.5-flash",
        config=types.GenerateContentConfig(
            system_instruction=system_prompts[ai_role]
        )
    )
    st.session_state.messages = []

# 4. Main Interface Screen
st.title(f"✨ GammaAI Workspace: {ai_role}")
st.caption("Your conversation history is safe. Feel free to switch roles in the left menu anytime!")

# emojis for chat avatars
for message in st.session_state.messages:
    avatar_icon = "🙋‍♀️" if message["role"] == "user" else "🌸"
    with st.chat_message(message["role"], avatar=avatar_icon):
        st.markdown(message["text"])

# 5. User Chat Input Handling
if user_input := st.chat_input("Send a message here..."):
    
    # Display user message instantly
    with st.chat_message("user", avatar="🙋‍♀️"):
        st.markdown(user_input)
    st.session_state.messages.append({"role": "user", "text": user_input})
    
    # Error handling
    with st.chat_message("assistant", avatar="🌸"):
        with st.spinner("GammaAI is thinking... 💕"):
            try:
                response = st.session_state.chat_session.send_message(user_input)
                st.markdown(response.text)
                st.session_state.messages.append({"role": "assistant", "text": response.text})
                
            except Exception as e:
                error_text = "⚠️ Google's servers are a bit overwhelmed right now. Please wait a sweet minute and try sending it again!"
                st.error(error_text)