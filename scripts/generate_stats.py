#!/usr/bin/env python3
"""Gera o card de estatisticas do GitHub."""

import os

import requests

from profile_theme import format_number


def github_headers() -> dict[str, str]:
    token = os.environ.get("GITHUB_TOKEN")
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "FeeBraga-profile",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"
    return headers


def fetch_github_stats() -> dict[str, int]:
    username = "FeeBraga"
    headers = github_headers()

    try:
        user_response = requests.get(
            f"https://api.github.com/users/{username}",
            headers=headers,
            timeout=20,
        )
        user_response.raise_for_status()
        user_data = user_response.json()

        repos_response = requests.get(
            f"https://api.github.com/users/{username}/repos?per_page=100",
            headers=headers,
            timeout=20,
        )
        repos_response.raise_for_status()
        repos_data = repos_response.json()

        commits = 0
        commits_response = requests.get(
            "https://api.github.com/search/commits",
            params={"q": f"author:{username}", "per_page": 1},
            headers={**headers, "Accept": "application/vnd.github.cloak-preview+json"},
            timeout=20,
        )
        if commits_response.ok:
            commits = commits_response.json().get("total_count", 0)

        return {
            "public_repos": user_data.get("public_repos", 0),
            "followers": user_data.get("followers", 0),
            "following": user_data.get("following", 0),
            "stars": sum(repo.get("stargazers_count", 0) for repo in repos_data if isinstance(repo, dict)),
            "forks": sum(repo.get("forks_count", 0) for repo in repos_data if isinstance(repo, dict)),
            "commits": commits,
        }
    except Exception as error:
        print(f"Error fetching GitHub stats: {error}")
        return {
            "public_repos": 0,
            "followers": 0,
            "following": 0,
            "stars": 0,
            "forks": 0,
            "commits": 0,
        }


def generate_stats_svg(stats: dict[str, int]) -> None:
    metrics = [
        ("Commits", stats["commits"], "#58A6FF"),
        ("Repos", stats["public_repos"], "#00FF94"),
        ("Followers", stats["followers"], "#FF00FF"),
        ("Stars", stats["stars"], "#FFD43B"),
    ]
    rows = "".join(
        f"""
  <g transform="translate(24 {49 + index * 37})">
    <rect width="352" height="29" rx="8" fill="#161B22" stroke="#30363D"/>
    <rect x="0" width="4" height="29" rx="2" fill="{color}"/>
    <text x="15" y="19" fill="#F0F6FC" font-family="Segoe UI, sans-serif" font-size="12">{label}</text>
    <text x="337" y="19" fill="{color}" text-anchor="end" font-family="Segoe UI, sans-serif" font-size="13" font-weight="700">{format_number(value)}</text>
  </g>"""
        for index, (label, value, color) in enumerate(metrics)
    )

    svg_content = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 220" width="400" height="220" role="img">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop stop-color="#0D1117"/>
      <stop offset="1" stop-color="#111827"/>
    </linearGradient>
  </defs>
  <rect width="400" height="220" rx="16" fill="url(#bg)" stroke="#30363D"/>
  <circle cx="374" cy="26" r="3" fill="#58A6FF">
    <animate attributeName="opacity" values=".25;1;.25" dur="2s" repeatCount="indefinite"/>
  </circle>
  <text x="24" y="29" fill="#58A6FF" font-family="Segoe UI, sans-serif" font-size="13" font-weight="700" letter-spacing="2">GITHUB // STATUS</text>
  <line x1="24" y1="38" x2="376" y2="38" stroke="#30363D"/>
  {rows}
  <g transform="translate(24 205)">
    <rect width="352" height="6" rx="3" fill="#21262D"/>
    <rect width="352" height="6" rx="3" fill="#58A6FF">
      <animate attributeName="width" values="24;352;24" dur="5s" repeatCount="indefinite"/>
    </rect>
  </g>
</svg>"""

    os.makedirs("profile", exist_ok=True)
    with open("profile/stats.svg", "w", encoding="utf-8") as file:
        file.write(svg_content)
    print("Generated stats.svg")


if __name__ == "__main__":
    generate_stats_svg(fetch_github_stats())
