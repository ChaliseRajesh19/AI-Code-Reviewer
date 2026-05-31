import json
from reviewer import new_history
from reviewer import review_code
from utils.formatter import formatter
from pydantic import BaseModel, ValidationError

class ReviewedCode(BaseModel):
    summary: str
    overall_score: int
    language: str
    issues: list
    strengths: list
    quick_wins: list
    learning_resources: list


def _extract_json(text):
    if not isinstance(text, str):
        return text
    stripped = text.strip()
    if stripped.startswith("```") and stripped.endswith("```"):
        lines = stripped.splitlines()
        if len(lines) >= 2:
            stripped = "\n".join(lines[1:-1]).strip()
    return stripped


def main():
    conversational_history = new_history()

    while True:
        raw_snippet = input("Enter a code snippet to review (or 'exit' to quit): ")
        if raw_snippet.lower() == 'exit':
            break
        if raw_snippet.lower() == 'clear':
            conversational_history = new_history()
            print("Conversation history cleared.")
            continue
        code_snippet = f"```\n{raw_snippet}\n```"

        reviewed_code = review_code(code_snippet, conversational_history)
        try:
            if isinstance(reviewed_code, str):
                reviewed_code = json.loads(_extract_json(reviewed_code))
            if isinstance(reviewed_code, dict) and "error" in reviewed_code:
                print(reviewed_code["error"])
                continue
            reviewed_code = ReviewedCode(**reviewed_code)
        except json.JSONDecodeError:
            print("Reviewer returned non-JSON output:", reviewed_code)
            continue
        except ValidationError as e:
            print("Error in review format:", e)
            continue
        result = formatter(reviewed_code.model_dump())

        
if __name__ == "__main__":
    main()


