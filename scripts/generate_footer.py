#!/usr/bin/env python3
"""Gera uma cena corrida pixelada inspirada em paisagens laterais."""

import os
import base64

import requests


def github_headers() -> dict[str, str]:
    token = os.environ.get("GITHUB_TOKEN")
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "FeeBraga-profile"}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    return headers


def fetch_profile_stats() -> tuple[int, int]:
    username = "FeeBraga"
    headers = github_headers()
    try:
        user_response = requests.get(
            f"https://api.github.com/users/{username}",
            headers=headers,
            timeout=20,
        )
        user_response.raise_for_status()
        repos = user_response.json().get("public_repos", 0)

        commits_response = requests.get(
            "https://api.github.com/search/commits",
            params={"q": f"author:{username}", "per_page": 1},
            headers={**headers, "Accept": "application/vnd.github.cloak-preview+json"},
            timeout=20,
        )
        commits = commits_response.json().get("total_count", 0) if commits_response.ok else 0
        return repos, commits
    except Exception as error:
        print(f"Error fetching profile stats: {error}")
        return 0, 0


def generate_footer_svg(repos: int, commits: int) -> None:
    repos_per_level = 5
    level = 1 + repos // repos_per_level
    level_progress = repos % repos_per_level
    progress = 112 * level_progress / repos_per_level
    cat_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "Cat.png")
    with open(cat_path, "rb") as cat_file:
        cat_data = base64.b64encode(cat_file.read()).decode("ascii")

    svg_content = f"""<svg xmlns="http://www.w3.org/2000/svg" width="900" height="186" viewBox="0 0 900 186" shape-rendering="crispEdges" role="img" aria-labelledby="title desc">
  <title id="title">Felipe Braga - cena pixelada</title>
  <desc id="desc">Gatinho desenvolvedor correndo em uma paisagem pixelada. Nivel {level}, {repos} repositorios.</desc>
  <defs>
    <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
      <stop stop-color="#101820"/><stop offset="1" stop-color="#080B0F"/>
    </linearGradient>
    <pattern id="scan" width="900" height="6" patternUnits="userSpaceOnUse">
      <rect width="900" height="3" fill="#000" opacity=".08"/>
    </pattern>
  </defs>

  <rect width="900" height="186" fill="url(#sky)"/>
  <rect width="900" height="186" fill="url(#scan)" opacity=".65"/>

  <!-- nuvens e lua em camadas lentas -->
  <g fill="#28343D" opacity=".6">
    <g>
      <animateTransform attributeName="transform" type="translate" values="0 0;-900 0" dur="56s" repeatCount="indefinite"/>
      <rect x="90" y="31" width="78" height="7"/><rect x="104" y="24" width="49" height="7"/>
      <rect x="310" y="55" width="64" height="7"/><rect x="323" y="48" width="37" height="7"/>
      <rect x="570" y="28" width="92" height="7"/><rect x="588" y="21" width="55" height="7"/>
      <rect x="990" y="31" width="78" height="7"/><rect x="1004" y="24" width="49" height="7"/>
    </g>
  </g>
  <g fill="#58A6FF" opacity=".18">
    <circle cx="790" cy="34" r="15"/>
    <circle cx="782" cy="29" r="15" fill="url(#sky)"/>
  </g>

  <!-- montanhas distantes -->
  <g fill="#19232C" opacity=".9">
    <g>
      <animateTransform attributeName="transform" type="translate" values="0 0;-900 0" dur="38s" repeatCount="indefinite"/>
      <path d="M0 132 L70 72 L140 132 ZM105 132 L190 48 L275 132 ZM245 132 L350 63 L455 132 ZM430 132 L510 80 L590 132 ZM560 132 L690 40 L820 132 ZM790 132 L875 70 L950 132 Z"/>
      <path d="M900 132 L970 72 L1040 132 ZM1005 132 L1090 48 L1175 132 ZM1145 132 L1250 63 L1355 132 Z"/>
    </g>
  </g>

  <!-- cidade em movimento medio -->
  <g fill="#111820">
    <g>
      <animateTransform attributeName="transform" type="translate" values="0 0;-900 0" dur="24s" repeatCount="indefinite"/>
      <rect x="15" y="111" width="42" height="35"/><rect x="64" y="91" width="35" height="55"/>
      <rect x="108" y="105" width="55" height="41"/><rect x="175" y="82" width="39" height="64"/>
      <rect x="230" y="101" width="58" height="45"/><rect x="304" y="88" width="43" height="58"/>
      <rect x="366" y="112" width="71" height="34"/><rect x="454" y="96" width="48" height="50"/>
      <rect x="520" y="78" width="38" height="68"/><rect x="575" y="104" width="66" height="42"/>
      <rect x="660" y="87" width="48" height="59"/><rect x="728" y="108" width="72" height="38"/>
      <rect x="915" y="111" width="42" height="35"/><rect x="964" y="91" width="35" height="55"/>
    </g>
  </g>

  <!-- gramado e trilha -->
  <rect y="146" width="900" height="40" fill="#1B2523"/>
  <rect y="146" width="900" height="5" fill="#8CC63F" opacity=".85"/>
  <g fill="#101513">
    <g>
      <animateTransform attributeName="transform" type="translate" values="0 0;-72 0" dur="1.1s" repeatCount="indefinite"/>
      <rect x="0" y="151" width="42" height="35"/><rect x="72" y="151" width="42" height="35"/>
      <rect x="144" y="151" width="42" height="35"/><rect x="216" y="151" width="42" height="35"/>
      <rect x="288" y="151" width="42" height="35"/><rect x="360" y="151" width="42" height="35"/>
      <rect x="432" y="151" width="42" height="35"/><rect x="504" y="151" width="42" height="35"/>
      <rect x="576" y="151" width="42" height="35"/><rect x="648" y="151" width="42" height="35"/>
      <rect x="720" y="151" width="42" height="35"/><rect x="792" y="151" width="42" height="35"/>
      <rect x="864" y="151" width="42" height="35"/>
    </g>
  </g>

  <!-- HUD do nivel -->
  <g font-family="monospace">
    <rect x="18" y="14" width="190" height="31" rx="3" fill="#080B0F" stroke="#30363D"/>
    <text x="30" y="35" fill="#8CC63F" font-size="13" font-weight="700">LV {level}</text>
    <rect x="76" y="25" width="112" height="8" fill="#25302D"/>
    <rect x="76" y="25" width="{progress:.1f}" height="8" fill="#8CC63F"/>
    <text x="222" y="32" fill="#8B949E" font-size="9" text-anchor="start">{repos} REPOS</text>
  </g>

  <!-- Gatinho escolhido para o perfil -->
  <g transform="translate(150 146)">
    <animateTransform attributeName="transform" type="translate"
      values="150 146;150 140;150 146" dur=".48s" repeatCount="indefinite"/>
    <image x="-18" y="-118" width="126" height="126"
      href="data:image/png;base64,{cat_data}" preserveAspectRatio="xMidYMid meet"/>
  </g>

  <rect x=".5" y=".5" width="899" height="185" fill="none" stroke="#8CC63F" stroke-opacity=".35"/>
</svg>"""

    os.makedirs("profile", exist_ok=True)
    with open("profile/footer.svg", "w", encoding="utf-8") as file:
        file.write(svg_content)
    print(f"Generated footer.svg (level {level}, repos {repos}, commits {commits})")


if __name__ == "__main__":
    repos, commits = fetch_profile_stats()
    generate_footer_svg(repos, commits)
