"""Run `pytest` to test your server.py, or `LAB=solution pytest` for the answer."""
import asyncio
import importlib.util
import json
import os
from pathlib import Path

from mcp import Client

from shop import Shop

_folder = Path(__file__).parent / ("solution" if os.getenv("LAB") == "solution" else "")
_spec = importlib.util.spec_from_file_location("lab_server", _folder / "server.py")
lab = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(lab)


def use(shop, action):
    """Connect a client to the server in memory, and run action(client)."""
    async def main():
        async with Client(lab.build_server(shop)) as client:
            return await action(client)
    return asyncio.run(main())


def call(shop, tool, **arguments):
    result = use(shop, lambda client: client.call_tool(tool, arguments))
    return result.is_error, "".join(block.text for block in result.content)


def tools():
    return {t.name: t for t in use(Shop(), lambda c: c.list_tools()).tools}


# --- Part 1: tools Claude can choose and use ------------------------------------

def test_01_names_say_what_the_tools_do():
    assert set(tools()) == {"find_parts", "get_part", "reserve_part"}


def test_02_descriptions_explain_when_to_use_each_tool():
    for name, tool in tools().items():
        assert len(tool.description.split()) >= 20, f"{name}: say what, when and any limits"


def test_03_every_parameter_is_described():
    for name, tool in tools().items():
        for parameter, schema in tool.input_schema["properties"].items():
            assert schema.get("description"), f"{name}.{parameter} has no description"


def test_04_read_only_tools_are_marked():
    marked = {n: bool(t.annotations and t.annotations.read_only_hint) for n, t in tools().items()}
    assert marked == {"find_parts": True, "get_part": True, "reserve_part": False}


# --- Part 2: results worth reading ----------------------------------------------

def test_05_private_and_useless_fields_are_left_out():
    for text in (call(Shop(), "find_parts", query="chain")[1], call(Shop(), "get_part", part_id="chain-9")[1]):
        assert "chain-9" in text
        assert "supplier_cost" not in text and "7.1" not in text
        assert "internal_ref" not in text and "ZX-" not in text


def test_06_long_results_are_cut_and_say_so():
    _, text = call(Shop(), "find_parts", query="chain")
    result = json.loads(text)
    assert len(result["parts"]) == 3
    assert result["total_matches"] == 4
    assert result["note"], "tell Claude there is more, and how to get it"
    assert "note" not in json.loads(call(Shop(), "find_parts", query="tube")[1])


# --- Part 3: errors that help ----------------------------------------------------

def test_07_unknown_part_explains_what_to_do_next():
    error, text = call(Shop(), "get_part", part_id="chain-99")
    assert error
    assert "find_parts" in text, "say how to get a valid ID"
    assert "SELECT" not in text, "do not reveal how the system works"


def test_08_cannot_reserve_more_than_there_are():
    shop = Shop()
    error, text = call(shop, "reserve_part", part_id="chain-9", quantity=5, request_id="a")
    assert error and "4" in text, "say how many are left"
    assert shop.get("chain-9").stock == 4


def test_09_nonsense_quantities_are_refused():
    shop = Shop()
    for quantity in (0, -3, 500):
        assert call(shop, "reserve_part", part_id="tube-700", quantity=quantity, request_id="a")[0]
    assert shop.get("tube-700").stock == 40


def test_10_a_retry_does_not_reserve_twice():
    shop = Shop()
    for _ in range(2):
        error, _ = call(shop, "reserve_part", part_id="chain-9", quantity=1, request_id="order-7")
        assert not error
    assert shop.get("chain-9").stock == 3
    call(shop, "reserve_part", part_id="chain-9", quantity=1, request_id="order-8")
    assert shop.get("chain-9").stock == 2


# --- Part 4: more than tools ------------------------------------------------------

def test_11_opening_hours_are_a_resource():
    result = use(Shop(), lambda client: client.read_resource("shop://opening-hours"))
    assert "Thursday" in result.contents[0].text


def test_12_stock_check_is_a_prompt():
    result = use(Shop(), lambda client: client.get_prompt("stock_check", {"part_name": "9-speed chain"}))
    assert "9-speed chain" in result.messages[0].content.text
