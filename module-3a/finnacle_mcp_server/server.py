"""FinnacleDesk's MCP server, built with FastMCP.

Each @mcp.tool() function becomes a tool the AI model can ask for. The model sees
the tool's name, its description (the docstring) and its inputs (the parameters),
so write the description for the model: what the tool returns, and in what format.
"""

import csv
import json
import logging
from pathlib import Path
from typing import Annotated

from dotenv import load_dotenv
from mcp.server.fastmcp import Context, FastMCP
from pydantic import BaseModel, ConfigDict, Field

import handbook_search

load_dotenv()  # this server runs in its own process, so it loads .env itself
logger = logging.getLogger(__name__)

mcp = FastMCP("finnacle")


def asker_id_from(ctx: Context) -> str | None:
    """Who is asking. The desk puts it in the request's _meta; the model never sees it.

    _meta is an object, not a dictionary, so read it with getattr().
    """
    return getattr(ctx.request_context.meta, "asker_id", None)


class SearchHandbookInput(BaseModel):
    """The checked input of search_handbook."""
    question: str = Field(min_length=1, max_length=500)


@mcp.tool()
def search_handbook(
    question: Annotated[str, Field(min_length=1, max_length=500,
                                   description="The Finance policy question, as plain text of 1 to 500 characters.")],
    ctx: Context,
) -> str:
    """Search the FinWorks Finance Policy handbook.

    Input: question, plain text of 1 to 500 characters, for example "What is the meal limit for Grade 3?".
    Returns: a JSON list of up to 5 passages, best match first. Each passage has rule_id
    (for example FIN-001), title, text, source, and score (0 to 1). Cite rule IDs only from these passages.
    """
    logger.info("search_handbook called by %s", asker_id_from(ctx))
    checked = SearchHandbookInput(question=question)
    return json.dumps(handbook_search.search(checked.question), ensure_ascii=False)


# Module 3a: add the get_my_expense_claims tool below this line.

CLAIMS_FILE = Path(__file__).resolve().parent.parent / "data" / "expense_claims.csv"


class GetMyExpenseClaimsInput(BaseModel):
    """The checked input of get_my_expense_claims: no fields at all.

    extra="forbid" rejects any argument, so the model has no way to name an employee.
    """
    model_config = ConfigDict(extra="forbid")


def _read_claims_of(asker_id: str) -> list[dict]:
    """The asker's claims from the CSV, newest expense date first. Read on every call, so it is always current."""
    with CLAIMS_FILE.open(newline="", encoding="utf-8") as f:
        rows = [row for row in csv.DictReader(f) if row["employee_id"] == asker_id]
    for row in rows:
        row["amount"] = int(row["amount"])
    # YYYY-MM-DD strings sort in date order, so a plain string sort is enough.
    rows.sort(key=lambda row: row["expense_date"], reverse=True)
    return rows


@mcp.tool()
def get_my_expense_claims(ctx: Context) -> str:
    """List the expense claims of the employee who is asking, newest first.

    Input: none. The tool takes no arguments; the desk tells it who is asking, so it can only ever
    return that employee's own claims. Use it for questions such as "What is the status of my last claim?".
    Returns: a JSON list of claims, newest expense date first (the first one is the employee's last claim),
    or an empty list if they have none. Each claim has:
    - claim_id: the claim's ID, for example EXP-0031
    - employee_id: the employee's ID, for example E012
    - expense_date: the date the expense happened, YYYY-MM-DD
    - vendor: where the money was spent, for example Cafe Aroma
    - category: meal, local_conveyance, client_entertainment, and so on
    - amount: the amount claimed, a whole number of Indian rupees (no currency sign)
    - status: approved, pending or rejected
    - decided_by: who decided it, for example AUTO-001; empty ("") while the claim is pending
    - submitted_on: the date the claim was submitted, YYYY-MM-DD
    """
    GetMyExpenseClaimsInput()  # the (empty) input, checked
    asker_id = asker_id_from(ctx)
    if not asker_id:
        raise ValueError("No asker_id in request metadata: the desk must say who is asking.")
    claims = _read_claims_of(asker_id)
    logger.info("get_my_expense_claims called by %s: %d claims", asker_id, len(claims))
    return json.dumps(claims, ensure_ascii=False)
