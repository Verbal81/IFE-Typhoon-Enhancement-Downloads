"""Sofortige Eingangsbestätigung für neue Meldungen (GitHub Issues).

Kostet nichts und ruft keine KI auf. Die eigentliche erste Hilfe schreibt
eine geplante Aufgabe in Carlos Claude-Projekt. Sie sucht Meldungen mit
dem Label `wartet-auf-erste-hilfe`.
"""

import json
import os
import pathlib
import urllib.request

REPO = os.environ["GITHUB_REPOSITORY"]
TOKEN = os.environ["GITHUB_TOKEN"]
WARTET = "wartet-auf-erste-hilfe"

FUSS = "\n\n---\n_🤖 **Typhoon Support**: automatische Antwort._"

EINGANG = (
    "Danke für deine Meldung! Sie ist angekommen.\n\n"
    "**Hier gibt es Support nur für den Typhoon Enhancement (Einsitzer).**\n\n"
    "Meist am selben Tag (morgens oder abends) bekommst du hier eine **erste Hilfe** mit den wahrscheinlichsten Ursachen. "
    "Falls noch nicht geschehen: Im Programm **„Status und Hilfe“** das **Support-ZIP** erstellen und hier anhängen. "
    "Hinweis: Es kann deinen Windows-Benutzernamen enthalten und ist hier öffentlich sichtbar." + FUSS
)

HINWEIS = "Danke für deinen Hinweis! Er ist auf der Liste, Carlo schaut ihn sich an." + FUSS


def github(method, pfad, daten=None):
    req = urllib.request.Request(
        f"https://api.github.com/repos/{REPO}/{pfad}",
        method=method,
        data=json.dumps(daten).encode() if daten is not None else None,
        headers={
            "Authorization": f"Bearer {TOKEN}",
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
        },
    )
    with urllib.request.urlopen(req) as antwort:
        return json.load(antwort)


def main():
    ereignis = json.loads(pathlib.Path(os.environ["GITHUB_EVENT_PATH"]).read_text(encoding="utf-8"))
    issue = ereignis["issue"]
    nummer = issue["number"]
    labels = {l["name"] for l in issue.get("labels", [])}

    if "hinweis" in labels:
        github("POST", f"issues/{nummer}/comments", {"body": HINWEIS})
        print(f"Dank für Hinweis #{nummer} gepostet.")
        return

    github("POST", f"issues/{nummer}/comments", {"body": EINGANG})
    github("POST", f"issues/{nummer}/labels", {"labels": [WARTET]})
    print(f"Eingang von Meldung #{nummer} bestätigt.")


if __name__ == "__main__":
    main()
