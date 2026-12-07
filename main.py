"""Command-line entry point for the workflow."""
import logging

from graph import workflow


def main() -> None:
    logging.basicConfig(level=logging.INFO, format="%(levelname)s | %(message)s")
    topic = input("Enter a research topic: ").strip()
    if not topic:
        print("Please enter a non-empty topic.")
        return

    initial_state = {
        "topic": topic,
        "evidence": "",
        "draft": "",
        "feedback": "",
        "score": 0,
        "revision_count": 0,
        "status": "Started",
    }
    print("\\nStarting Researcher -> Writer -> Reviewer workflow...\\n")
    final_state = workflow.invoke(initial_state)

    print("\\n" + "=" * 72)
    print("FINAL GENERATED ANSWER")
    print("=" * 72)
    print(final_state["draft"])
    print("\\n" + "=" * 72)
    print("REVIEW FEEDBACK")
    print("=" * 72)
    print(final_state["feedback"])
    print("\\n" + "=" * 72)
    print("FINAL STATE SUMMARY")
    print("=" * 72)
    for key, value in final_state.items():
        if key in {"evidence", "draft", "feedback"}:
            print(f"{key}: {len(value)} characters")
        else:
            print(f"{key}: {value}")


if __name__ == "__main__":
    main()
