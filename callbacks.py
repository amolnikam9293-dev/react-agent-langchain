from typing import Any
from uuid import UUID
from langchain_core.callbacks.base import BaseCallbackHandler
from langchain_classic.schema import LLMResult

class AgentCallbackHandler(BaseCallbackHandler):
        async def on_llm_start(
        self,
        serialized: dict[str, Any],
        prompts: list[str],
        *,
        run_id: UUID,
        parent_run_id: UUID | None = None,
        tags: list[str] | None = None,
        metadata: dict[str, Any] | None = None,
        **kwargs: Any,
        ) -> None:
            """Run when the model starts running."""
            print(f"***Prompt to LLM was: ***\n{prompts[0]}")
            print("*********")
        
        async def on_llm_end(
        self,
        response: LLMResult,
        *,
        run_id: UUID,
        parent_run_id: UUID | None = None,
        tags: list[str] | None = None,
        **kwargs: Any,
        ) -> None:
            """Run when the model ends running.

            Args:
                response: The response which was generated.
                run_id: The run ID. This is the ID of the current run.
                parent_run_id: The parent run ID. This is the ID of the parent run.
                tags: The tags.
                **kwargs: Additional keyword arguments.
            """
            print(f"***LLM Response: ***\n{response.generations[0][0].text}")
            print("******")