def row_to_text(row: dict) -> str:
    lines = []
    for key, value in row.items():
        if value is None:
            continue
        text_value = str(value).strip()
        if not text_value:
            continue
        lines.append(f"{key}: {text_value}")
    return "\n".join(lines)