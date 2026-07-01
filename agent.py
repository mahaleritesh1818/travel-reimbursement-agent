import json
import os

from dotenv import load_dotenv
from langchain_groq import ChatGroq

from prompts import SYSTEM_PROMPT
from tools import read_policy, check_receipts,calculate_approved_amount

load_dotenv()


class TravelReimbursementAgent:

    def __init__(self):

        self.llm = ChatGroq(
            model="llama-3.3-70b-versatile",
            temperature=0,
            api_key=os.getenv("GROQ_API_KEY"),
        )

        self.tools = {
            "read_policy": read_policy,
            "check_receipts": check_receipts,
            "calculate_approved_amount": calculate_approved_amount
        }

    def process_claim(self, claim):

        conversation = f"""
{SYSTEM_PROMPT}

Employee Claim:
{json.dumps(claim, indent=4)}
"""

        while True:

            response = self.llm.invoke(conversation)
            llm_response = response.content.strip()

            print("\nLLM:")
            print(llm_response)

            try:
                response_json = json.loads(llm_response)

            except Exception:

                return {
                    "error": "Invalid JSON returned by LLM",
                    "response": llm_response
                }

            # ---------- Tool Call ----------
            if "tool" in response_json:

                tool_name = response_json["tool"]

                if tool_name not in self.tools:
                    return {"error": f"Unknown tool: {tool_name}"}

                if tool_name == "read_policy":
                    tool_result = self.tools[tool_name]()

                else:
                    tool_result = self.tools[tool_name](claim)

                conversation += f"""

Tool Used:
{tool_name}

Tool Result:
{json.dumps(tool_result, indent=4)}

If you need another tool, request it.
Otherwise return the final JSON.
"""

                continue

            # ---------- Final Response ----------
            return response_json