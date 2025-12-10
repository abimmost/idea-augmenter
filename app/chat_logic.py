import os
from typing import Optional
from pydantic import BaseModel, Field
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import SystemMessage, HumanMessage
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


class IdeaOption(BaseModel):
    """Represents a single creative idea option."""
    project_name: str = Field(description="Professional project name")
    description: str = Field(description="One-sentence project description")
    keywords: list[str] = Field(description="Three relevant keywords", min_length=3, max_length=3)


class CreativeResponse(BaseModel):
    """Contains three creative idea options."""
    options: list[IdeaOption] = Field(description="Three distinct creative options", min_length=3, max_length=3)
    raw_response: str = Field(description="Raw response from the model")


class CreativeIdeator:
    """Handles Creative Ideator AI logic using Gemini API."""
    
    SYSTEM_PROMPT = (
        "You are a professional Creative Ideator. For any user input, you must generate "
        "3 distinct, well-formatted, and professional options for a project name, "
        "a one-sentence description, and three relevant keywords. "
        "Avoid adding any text-formatting to your responses."
    )
    
    def __init__(self):
        """Initialize the Creative Ideator with Gemini API configuration."""
        self.api_key = os.getenv("GEMINI_API_KEY")
        self.model_name = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")
        
        if not self.api_key:
            raise ValueError("GEMINI_API_KEY not found in environment variables")
        
        # Initialize the ChatGoogleGenerativeAI model
        self.llm = ChatGoogleGenerativeAI(
            model=self.model_name,
            google_api_key=self.api_key,
            temperature=0.7,
            convert_system_message_to_human=True
        )
    
    def generate_ideas(self, user_input: str) -> Optional[str]:
        """
        Generate creative ideas based on user input.
        
        Args:
            user_input: The user's simple idea
            
        Returns:
            The AI-generated creative response as a string, or None if error occurs
        """
        if not user_input or not user_input.strip():
            return "Error: Please provide a valid idea to augment."
        
        try:
            # Create messages for the model
            messages = [
                SystemMessage(content=self.SYSTEM_PROMPT),
                HumanMessage(content=user_input.strip())
            ]
            
            # Invoke the model
            response = self.llm.invoke(messages)
            
            # Extract the content from the response
            if hasattr(response, 'content'):
                return response.content
            else:
                return str(response)
                
        except Exception as e:
            error_msg = f"Error generating ideas: {str(e)}"
            print(error_msg)  # Log to console
            return f"⚠️ {error_msg}\n\nPlease check your API key and internet connection."
    
    def process_user_submission(self, user_input: str) -> str:
        """
        Process user submission when submit button is clicked.
        
        Args:
            user_input: The user's input idea
            
        Returns:
            Formatted response message
        """
        if not user_input or not user_input.strip():
            return "⚠️ Please enter an idea before submitting."
        
        # Generate ideas using Gemini
        result = self.generate_ideas(user_input)
        
        if result:
            return result
        else:
            return "⚠️ Failed to generate ideas. Please try again."


# Create a singleton instance
_ideator_instance: Optional[CreativeIdeator] = None


def get_ideator() -> CreativeIdeator:
    """Get or create the CreativeIdeator singleton instance."""
    global _ideator_instance
    
    if _ideator_instance is None:
        try:
            _ideator_instance = CreativeIdeator()
        except Exception as e:
            raise RuntimeError(f"Failed to initialize Creative Ideator: {str(e)}")
    
    return _ideator_instance


def handle_submit(user_input: str) -> str:
    """
    Handle submit button click event.
    
    Args:
        user_input: The user's input text
        
    Returns:
        Response message to display to the user
    """
    try:
        ideator = get_ideator()
        return ideator.process_user_submission(user_input)
    except Exception as e:
        return f"⚠️ System Error: {str(e)}\n\nPlease ensure your .env file is configured correctly."
