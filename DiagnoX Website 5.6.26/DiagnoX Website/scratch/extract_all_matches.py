import json

log_path = r"C:\Users\Kalaiarasu\.gemini\antigravity\brain\446d47f4-bdf8-4bd0-880e-ff88905ca9fc\.system_generated\logs\transcript.jsonl"
out_path = r"d:\DiagnoX Startup\Website\scratch\all_matches.txt"

with open(log_path, "r", encoding="utf-8") as f, open(out_path, "w", encoding="utf-8") as out:
    for idx, line in enumerate(f):
        if "trust-cta" in line:
            try:
                data = json.loads(line)
                out.write(f"Line {idx}: step_index={data.get('step_index')}, source={data.get('source')}, type={data.get('type')}, status={data.get('status')}\n")
                content = data.get('content', '')
                if not content and 'tool_calls' in data:
                    # check arguments of tool calls
                    content = str(data['tool_calls'])
                # Check if it has a non-truncated markup
                if "A unified platform" in content:
                    out.write(f"  Contains 'A unified platform' (length: {len(content)})\n")
            except Exception as e:
                out.write(f"Line {idx}: error parsing JSON: {e}\n")
