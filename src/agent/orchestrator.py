import json
from typing import List, Dict, Any
from src.llm.client import LLMClient
from src.llm.prompts import SYSTEM_PROMPT, get_tool_definitions
from src.tools.search_restaurants import SearchRestaurantsTool
from src.tools.check_availability import CheckAvailabilityTool
from src.tools.make_reservation import MakeReservationTool
from src.tools.modify_reservation import ModifyReservationTool
from src.tools.recommend_restaurant import RecommendRestaurantTool
from src.database.db_manager import DatabaseManager

class AgentOrchestrator:
    def __init__(self, db_manager: DatabaseManager):
        self.llm = LLMClient()
        self.db = db_manager

        # Initialize tools
        self.tools = {
            'search_restaurants': SearchRestaurantsTool(db_manager),
            'check_availability': CheckAvailabilityTool(db_manager),
            'make_reservation': MakeReservationTool(db_manager),
            'modify_reservation': ModifyReservationTool(db_manager),
            'recommend_restaurant': RecommendRestaurantTool(db_manager)
        }

    def process_message(self, user_message: str, conversation_history: List[Dict]) -> str:
        """Process user message and return response"""
        try:
            # Add user message to history
            messages = conversation_history + [
                {"role": "user", "content": user_message}
            ]

            # Get LLM response with tools
            response = self.llm.chat(
                messages=messages,
                tools=get_tool_definitions()
            )

            if not response:
                return "I'm having trouble connecting right now. Please try again."

            assistant_message = response.choices[0].message

            # Check if LLM wants to use tools
            if assistant_message.tool_calls:
                # Execute tools
                tool_results = []
                for tool_call in assistant_message.tool_calls:
                    function_name = tool_call.function.name
                    function_args = json.loads(tool_call.function.arguments)

                    # Execute the tool
                    if function_name in self.tools:
                        result = self.tools[function_name].execute(**function_args)
                        tool_results.append({
                            "tool_call_id": tool_call.id,
                            "role": "tool",
                            "name": function_name,
                            "content": json.dumps(result)
                        })

                # Send tool results back to LLM for final response
                messages.append({
                    "role": "assistant",
                    "content": assistant_message.content,
                    "tool_calls": assistant_message.tool_calls
                })
                messages.extend(tool_results)

                final_response = self.llm.chat(messages=messages)

                if final_response:
                    return final_response.choices[0].message.content
                else:
                    return "I completed the action but had trouble formulating a response."

            else:
                # Direct response without tools
                return assistant_message.content

        except Exception as e:
            print(f"Orchestrator error: {e}")
            return f"I encountered an error: {str(e)}. Please try rephrasing your request."
