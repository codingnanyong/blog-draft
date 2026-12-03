"""Find or create the Linear issue associated with a feature branch."""

from __future__ import annotations

import json
import os
import sys
import urllib.error
import urllib.request
from typing import Any

LINEAR_API_URL = "https://api.linear.app/graphql"


def graphql(query: str, variables: dict | None = None) -> dict:
    request = urllib.request.Request(
        LINEAR_API_URL,
        data=json.dumps({"query": query, "variables": variables or {}}).encode(),
        headers={
            "Authorization": os.environ["LINEAR_API_KEY"],
            "Content-Type": "application/json",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            return json.loads(response.read().decode())
    except urllib.error.HTTPError as exc:
        raise SystemExit(f"Linear HTTP {exc.code}; response body withheld. Check credentials and API limits.") from None
    except urllib.error.URLError:
        raise SystemExit("Linear network request failed; check connectivity.") from None
    except (ValueError, UnicodeDecodeError):
        raise SystemExit("Linear returned an invalid JSON response; body withheld.") from None


def data_or_die(body: dict) -> dict:
    if body.get("errors"):
        raise SystemExit("Linear API returned errors; response body withheld. Check the service and issue configuration.")
    data = body.get("data")
    if not data:
        raise SystemExit("Linear API returned no data; response body withheld.")
    return data


def select_project(nodes: list[dict[str, Any]], slug: str, name: str) -> dict[str, Any]:
    for node in nodes:
        if node.get("slugId") == slug or node.get("id") == slug:
            return node
    matches = [node for node in nodes if node.get("name") == name]
    if len(matches) == 1:
        return matches[0]
    raise SystemExit(
        f"Linear project was not found for slug={slug!r} name={name!r}; "
        f"candidates={[node.get('name') for node in nodes]}"
    )


def validate_issue(issue: dict[str, Any], team_id: str, project_id: str, *, allow_completed: bool = False) -> None:
    if (issue.get("team") or {}).get("id") != team_id:
        raise SystemExit(f"Linear issue {issue['identifier']} is not in the configured team")
    if (issue.get("project") or {}).get("id") != project_id:
        raise SystemExit(f"Linear issue {issue['identifier']} is not in the configured project")
    state_type = (issue.get("state") or {}).get("type")
    if state_type == "canceled" or (state_type == "completed" and not allow_completed):
        state_name = (issue.get("state") or {}).get("name", "closed")
        raise SystemExit(f"Linear issue {issue['identifier']} is already {state_name}")


def reopen_issue(issue: dict[str, Any], team_id: str, fields: str) -> dict[str, Any]:
    """Move a Done week issue back to In Progress for a follow-up PR on its branch."""
    states = data_or_die(
        graphql(
            """
            query($id: String!) {
              team(id: $id) { states { nodes { id name type position } } }
            }
            """,
            {"id": team_id},
        )
    )["team"]["states"]["nodes"]
    started = sorted((s for s in states if s["type"] == "started"), key=lambda s: s["position"])
    target = next((s for s in started if s["name"] == "In Progress"), started[0] if started else None)
    if not target:
        raise SystemExit("Linear team has no started state to reopen into")
    updated = data_or_die(
        graphql(
            f"""
            mutation($id: String!, $state: String!) {{
              issueUpdate(id: $id, input: {{ stateId: $state }}) {{ success issue {{ {fields} }} }}
            }}
            """,
            {"id": issue["id"], "state": target["id"]},
        )
    )["issueUpdate"]
    if not updated["success"] or not updated["issue"]:
        raise SystemExit(f"Linear issueUpdate failed while reopening {issue['identifier']}; response body withheld.")
    return updated["issue"]


def main() -> None:
    title = os.environ["LINEAR_ISSUE_TITLE"].strip()
    team_key = os.environ.get("LINEAR_TEAM_KEY", "COD")
    project_slug = os.environ["LINEAR_PROJECT_SLUG"]
    project_name = os.environ["LINEAR_PROJECT_NAME"]
    automation_key = os.environ["LINEAR_AUTOMATION_KEY"].strip()
    existing_identifier = os.environ.get("LINEAR_EXISTING_IDENTIFIER", "").strip()
    source_branch = os.environ["SOURCE_BRANCH"].strip()
    marker = f"Automation-Key: {automation_key}"

    teams = data_or_die(
        graphql(
            """
            query($key: String!) {
              teams(filter: { key: { eq: $key } }) {
                nodes { id key activeCycle { id number } }
              }
            }
            """,
            {"key": team_key},
        )
    )["teams"]["nodes"]
    if len(teams) != 1:
        raise SystemExit(f"Expected one Linear team for {team_key}, found {len(teams)}")
    team = teams[0]

    projects = data_or_die(
        graphql(
            """
            query($slug: String!) {
              projects(filter: { slugId: { eq: $slug } }) { nodes { id name slugId url } }
            }
            """,
            {"slug": project_slug},
        )
    )["projects"]["nodes"]
    if not projects:
        projects = data_or_die(
            graphql(
                """
                query($name: String!) {
                  projects(filter: { name: { eq: $name } }) { nodes { id name slugId url } }
                }
                """,
                {"name": project_name},
            )
        )["projects"]["nodes"]
    project = select_project(projects, project_slug, project_name)

    fields = """
      id identifier url title description
      team { id key }
      project { id name url }
      state { id name type }
      cycle { id number }
    """
    issue: dict[str, Any] | None = None
    action = "reused"

    if existing_identifier:
        issue = data_or_die(
            graphql(
                f"query($id: String!) {{ issue(id: $id) {{ {fields} }} }}",
                {"id": existing_identifier},
            )
        ).get("issue")
        if not issue:
            raise SystemExit(f"Linear issue {existing_identifier} was not found")
    else:
        candidates = data_or_die(
            graphql(
                f"""
                query($marker: String!) {{
                  issues(first: 50, filter: {{ description: {{ contains: $marker }} }}) {{
                    nodes {{ {fields} }}
                  }}
                }}
                """,
                {"marker": marker},
            )
        )["issues"]["nodes"]
        matches = [
            candidate
            for candidate in candidates
            if marker in (candidate.get("description") or "")
            and (candidate.get("team") or {}).get("id") == team["id"]
        ]
        if len(matches) > 1:
            identifiers = [candidate["identifier"] for candidate in matches]
            raise SystemExit(f"Multiple Linear issues use {automation_key}: {identifiers}")
        if matches:
            issue = matches[0]

    if issue:
        # A cod-<n> branch names its week issue explicitly. When that week already
        # merged or published, the issue is Done; a follow-up PR reopens it, and
        # merging the PR closes it again.
        validate_issue(issue, team["id"], project["id"], allow_completed=bool(existing_identifier))
        if (issue.get("state") or {}).get("type") == "completed":
            issue = reopen_issue(issue, team["id"], fields)
            action = "reopened"
    else:
        description = (
            "Automatically created before the draft pull request.\n\n"
            f"Source branch: `{source_branch}`\n\n"
            f"{marker}"
        )
        issue_input: dict[str, Any] = {
            "teamId": team["id"],
            "projectId": project["id"],
            "title": title,
            "description": description,
        }
        # The weekly process runs on cycles, so a new issue joins the one that is
        # running when the branch is pushed. Between cycles there is none, and the
        # issue is simply created without one.
        active_cycle = team.get("activeCycle") or {}
        if active_cycle.get("id"):
            issue_input["cycleId"] = active_cycle["id"]

        created = data_or_die(
            graphql(
                f"""
                mutation($input: IssueCreateInput!) {{
                  issueCreate(input: $input) {{
                    success
                    issue {{ {fields} }}
                  }}
                }}
                """,
                {"input": issue_input},
            )
        )["issueCreate"]
        if not created["success"] or not created["issue"]:
            raise SystemExit("Linear issueCreate failed; response body withheld.")
        issue = created["issue"]
        validate_issue(issue, team["id"], project["id"])
        action = "created"

    print(
        json.dumps(
            {
                "action": action,
                "identifier": issue["identifier"],
                "url": issue["url"],
                "title": issue["title"],
                "cycle": (issue.get("cycle") or {}).get("number"),
            },
            ensure_ascii=False,
        )
    )


if __name__ == "__main__":
    sys.exit(main())
