#!/usr/bin/env python3
"""Gera o card de linguagens principais usando a API do GitHub."""

import os
from collections import Counter

import requests


COLORS = {
    "Python": "#3776AB",
    "JavaScript": "#F1E05A",
    "TypeScript": "#3178C6",
    "C#": "#A179DC",
    "C++": "#F34B7D",
    "HTML": "#E34C26",
    "CSS": "#563D7C",
    "Go": "#00ADD8",
    "Rust": "#DEA584",
    "Java": "#B07219",
}


def fetch_language_stats() -> list[tuple[str, int]]:
    username = "FeeBraga"
    token = os.environ.get("GITHUB_TOKEN")
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "FeeBraga-profile"}
    if token:
        headers["Authorization"] = f"Bearer {token}"

    try:
        response = requests.get(
            f"https://api.github.com/users/{username}/repos?per_page=100",
            headers=headers,
            timeout=20,
        )
        response.raise_for_status()
        repos_data = response.json()

        language_counter = Counter()
        for repo in repos_data:
            if isinstance(repo, dict) and repo.get("language"):
                language_counter[repo["language"]] += 1

        top_languages = language_counter.most_common(5)
        return top_languages or [("Python", 1), ("TypeScript", 1), ("C#", 1), ("JavaScript", 1), ("Other", 1)]
    except Exception as error:
        print(f"Error fetching language stats: {error}")
        return [("Python", 1), ("TypeScript", 1), ("C#", 1), ("JavaScript", 1), ("Other", 1)]


def generate_languages_svg(languages: list[tuple[str, int]]) -> None:
    total = sum(count for _, count in languages) or 1
    max_count = max(count for _, count in languages) or 1
    rows = []

    for index, (language, count) in enumerate(languages[:5]):
        percentage = count / total * 100
        color = COLORS.get(language, "#8B949E")
        bar_width = 210 * (count / max_count)
        y = 58 + index * 30
        rows.append(f"""
  <g transform="translate(24 {y})">
    <text x="0" y="13" fill="#F0F6FC" font-family="Segoe UI, sans-serif" font-size="11" font-weight="600">{language}</text>
    <rect x="94" y="1" width="210" height="12" rx="6" fill="#21262D"/>
    <rect x="94" y="1" width="0" height="12" rx="6" fill="{color}">
      <animate attributeName="width" values="0;{bar_width:.1f}" dur=".65s" begin="{index * 0.08:.2f}s" fill="freeze"/>
    </rect>
    <text x="352" y="12" fill="#8B949E" text-anchor="end" font-family="Segoe UI, sans-serif" font-size="11">{percentage:.0f}%</text>
  </g>""")

    svg_content = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 220" width="400" height="220" role="img">
  <defs>
    <linearGradient id="panel" x1="0" y1="0" x2="1" y2="1">
      <stop stop-color="#0D1117"/><stop offset="1" stop-color="#111827"/>
    </linearGradient>
  </defs>
  <rect width="400" height="220" rx="16" fill="url(#panel)" stroke="#30363D"/>
  <text x="24" y="29" fill="#00FFFF" font-family="Segoe UI, sans-serif" font-size="13" font-weight="700" letter-spacing="2">TOP LANGUAGES</text>
  <circle cx="374" cy="24" r="3" fill="#00FFFF">
    <animate attributeName="opacity" values=".25;1;.25" dur="2s" repeatCount="indefinite"/>
  </circle>
  <line x1="24" y1="38" x2="376" y2="38" stroke="#30363D"/>
  {''.join(rows)}
  <text x="376" y="205" fill="#8B949E" text-anchor="end" font-family="Segoe UI, sans-serif" font-size="9">repositorios com linguagem principal</text>
</svg>"""

    os.makedirs("profile", exist_ok=True)
    with open("profile/languages.svg", "w", encoding="utf-8") as file:
        file.write(svg_content)
    print("Generated languages.svg")


if __name__ == "__main__":
    generate_languages_svg(fetch_language_stats())
