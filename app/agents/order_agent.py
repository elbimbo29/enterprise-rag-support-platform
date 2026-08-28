"""
============================================================
Order Agent

Purpose:
    Uses an LLM to understand customer requests and
    select the appropriate order-related tool.

Available Tools:
    - lookup_order
    - track_order
    - request_refund

Sprint:
    Sprint 4 – Agent and Tool Calling
============================================================
"""

import json
import logging

from openai import AsyncOpenAI

from app.core.config import settings
from app.tools.registry import TOOL_DEFINITIONS, execute_tool

logger = logging.getLogger(__name__)


class OrderAgent:
    """Agent responsible for handling customer order requests."""

    def __init__(self) -> None:

        # ====================================================
        # CREATE LLM CLIENT
        #
        # Creates the connection to the OpenAI API.
        # ====================================================

        self.client = AsyncOpenAI(
            api_key=settings.openai_api_key,
        )

        # ====================================================
        # SELECT LLM MODEL
        #
        # Gets the model name from the application settings.
        # ====================================================

        self.model = settings.openai_model

    async def run(self, message: str) -> str:
        """
        Process a customer request using the Agent loop.

        The Agent repeatedly:
        1. Sends the conversation to the LLM.
        2. Checks whether the LLM requested a tool.
        3. Executes the requested tool.
        4. Sends the tool result back to the LLM.
        5. Repeats until the LLM produces a final answer.
        """

        # ====================================================
        # CONVERSATION STATE
        #
        # Stores the conversation that will be sent to
        # the LLM.
        # ====================================================

        messages = [
            {
                "role": "system",
                "content": (
                    "You are a helpful customer support "
                    "order assistant. Use the available "
                    "tools when they are appropriate."
                ),
            },
            {
                "role": "user",
                "content": message,
            },
        ]

        # ====================================================
        # AGENT LOOP SAFETY LIMIT
        #
        # Prevents the Agent from looping forever.
        # ====================================================

        max_iterations = 5
        iteration = 0

        # ====================================================
        # AGENT LOOP
        #
        # The Agent repeatedly asks the LLM what to do next.
        # ====================================================

        while True:

            # ====================================================
            # INCREMENT ITERATION COUNTER
            #
            # Keeps track of how many times the Agent has
            # gone through the LLM → Tool → LLM cycle.
            # ====================================================

            iteration += 1

            # ====================================================
            # SAFETY CHECK
            #
            # Stop the Agent if it has looped too many times.
            # ====================================================

            if iteration > max_iterations:

                logger.warning("Maximum agent iterations reached.")

                return "I'm sorry, but I wasn't able to " "complete your request."

            # ====================================================
            # LLM REQUEST
            #
            # Send the current conversation and the available
            # tool definitions to the LLM.
            #
            # The LLM decides whether it should:
            #   - answer directly
            #   - call a tool
            #   - call another tool
            # ====================================================

            response = await self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                tools=TOOL_DEFINITIONS,
            )

            # ====================================================
            # GET LLM RESPONSE
            #
            # Extract the LLM's message from the API response.
            # ====================================================

            assistant_message = response.choices[0].message

            # ====================================================
            # LLM RESPONSE INSPECTION
            #
            # Temporarily display what the LLM decided to do.
            #
            # This is useful while we are learning how
            # tool calling works.
            # ====================================================

            print()
            print("=" * 60)
            print("LLM RESPONSE INSPECTION")
            print("=" * 60)

            print("CONTENT:")
            print(assistant_message.content)

            print()
            print("TOOL CALLS:")
            print(assistant_message.tool_calls)

            print("=" * 60)

            # ====================================================
            # FINAL ANSWER CHECK
            #
            # If there are no tool calls, the LLM has decided
            # that it has enough information to answer.
            #
            # This ends the Agent loop.
            # ====================================================

            if not assistant_message.tool_calls:
                return assistant_message.content or ""

            # ====================================================
            # SAVE LLM TOOL-CALL MESSAGE
            #
            # Preserve the LLM's tool request in the conversation
            # history before adding the tool results.
            # ====================================================

            messages.append(assistant_message)

            # ====================================================
            # TOOL EXECUTION
            #
            # Execute every tool requested by the LLM.
            # Each tool call must receive its own tool result.
            # ====================================================

            for tool_call in assistant_message.tool_calls:

                tool_name = tool_call.function.name

                arguments = json.loads(
                    tool_call.function.arguments
                )

                logger.info(
                    "LLM requested tool: %s",
                    tool_name,
                )

                # ====================================================
                # EXECUTE TOOL THROUGH TOOL REGISTRY
                #
                # The Agent asks the Tool Registry to execute
                # the Python tool selected by the LLM.
                # ====================================================

                try:

                    tool_result = execute_tool(
                        tool_name=tool_name,
                        arguments=arguments,
                    )

                except Exception as exc:

                    # ====================================================
                    # TOOL EXECUTION EXCEPTION
                    #
                    # If the Python tool crashes, convert the
                    # exception into a normal tool result.
                    # ====================================================

                    logger.exception(
                        "Tool execution failed with an exception: %s",
                        exc,
                    )

                    tool_result = {
                        "success": False,
                        "error": "tool_execution_failed",
                        "message": (
                            "The requested tool could not be completed."
                        ),
                    }

                # ====================================================
                # RETURN TOOL RESULT TO LLM
                #
                # The tool result must use the SAME tool_call_id
                # that came from the LLM.
                # ====================================================

                messages.append(
                    {
                        "role": "tool",
                        "tool_call_id": tool_call.id,
                        "content": json.dumps(tool_result),
                    }
                )

            # ====================================================
            # LOOP BACK TO LLM
            #
            # The Agent has now:
            #
            # 1. Received the LLM tool call
            # 2. Executed the Python tool
            # 3. Added the tool result to the conversation
            #
            # Now we go back to the beginning of the loop
            # and ask the LLM what to do next.
            # ====================================================

            continue
