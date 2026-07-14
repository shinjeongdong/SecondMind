from pathlib import Path

PROMPT_DIR = Path("./backend/app/prompts")


def load_prompt(name: str, **kwargs):

    prompt = (PROMPT_DIR / name).read_text( # 프롬프트 파일 경로 지정 나누기 아님 + / +연결
        encoding="utf-8"
    )

    return prompt.format(**kwargs)