import difflib

def compare_documents(old_text: str, new_text: str):
    diff = difflib.unified_diff(
        old_text.splitlines(),
        new_text.splitlines(),
        fromfile="Previous",
        tofile="Current",
        lineterm=""
    )

    changes = [line for line in diff if line.startswith("+") or line.startswith("-")]

    return {
        "added_lines": [l for l in changes if l.startswith("+")],
        "removed_lines": [l for l in changes if l.startswith("-")],
        "total_changes": len(changes)
    }