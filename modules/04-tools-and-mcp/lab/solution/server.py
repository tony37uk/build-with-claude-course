"""Module 4 lab: one good solution. Try the lab before reading this."""
from typing import Annotated

from mcp.server.mcpserver import MCPServer
from mcp.server.mcpserver.exceptions import ToolError
from mcp.types import ToolAnnotations
from pydantic import Field

from shop import Shop

PartId = Annotated[str, Field(description="The part_id from find_parts, such as chain-9")]


def public(part):
    """Only what Claude needs. Choosing fields one by one keeps new ones private."""
    return {
        "part_id": part.part_id,
        "name": part.name,
        "price_gbp": part.price,
        "in_stock": part.stock,
    }


def build_server(shop):
    server = MCPServer(
        "bike-shop",
        instructions="Look up and reserve parts at a bike shop. Find a part_id first.",
    )

    def look_up(part_id):
        try:
            return shop.get(part_id)
        except KeyError:
            raise ToolError(
                f"There is no part with the ID {part_id!r}. Use find_parts to get a valid part_id."
            ) from None

    @server.tool(annotations=ToolAnnotations(read_only_hint=True))
    def find_parts(
        query: Annotated[str, Field(description="Words from the part's name, such as 'chain'")],
        limit: Annotated[int, Field(ge=1, le=20, description="The most results to return")] = 3,
    ) -> dict:
        """Search the shop's parts by name, and see their prices and stock.

        Use this first whenever a customer asks about a part, because the other
        tools need the part_id that it returns. It matches names only, so it
        cannot search by bike model. It does not include parts on order.
        """
        matches = [p for p in shop.parts if query.lower() in p.name.lower()]
        result = {"parts": [public(p) for p in matches[:limit]], "total_matches": len(matches)}
        if len(matches) > limit:
            result["note"] = "More parts match. Use a more specific query or a higher limit."
        return result

    @server.tool(annotations=ToolAnnotations(read_only_hint=True))
    def get_part(part_id: PartId) -> dict:
        """Get the current price and stock of one part.

        Use this to check a part again when you already have its part_id.
        To search by name, use find_parts instead.
        """
        return public(look_up(part_id))

    @server.tool(annotations=ToolAnnotations(
        read_only_hint=False, destructive_hint=False, idempotent_hint=True
    ))
    def reserve_part(
        part_id: PartId,
        quantity: Annotated[int, Field(ge=1, le=10, description="How many to reserve")],
        request_id: Annotated[str, Field(
            min_length=1,
            description="A unique ID for this reservation. Reuse it only to retry the same one",
        )],
    ) -> str:
        """Reserve a part for a customer, which lowers the stock others can buy.

        Use this only after the customer has asked to reserve a specific part and
        quantity. It does not take payment. Reservations cannot be undone here.
        """
        if request_id in shop.reservations:
            return shop.reservations[request_id]
        part = look_up(part_id)
        if part.stock < quantity:
            raise ToolError(
                f"Only {part.stock} of {part.name} in stock, so {quantity} cannot be reserved. "
                "Offer a smaller quantity or look for another part."
            )
        part.stock -= quantity
        message = f"Reserved {quantity} x {part.name}. {part.stock} left in stock."
        shop.reservations[request_id] = message
        return message

    @server.resource("shop://opening-hours")
    def opening_hours() -> str:
        """When the shop is open."""
        return "Tuesday to Saturday, 9:00 to 17:30. Thursday until 20:00."

    @server.prompt()
    def stock_check(part_name: str) -> str:
        """Check the stock of a part and suggest alternatives."""
        return (
            f"Check whether we have {part_name} in stock. "
            "If not, suggest the closest alternative we do have, with its price."
        )

    return server


if __name__ == "__main__":
    build_server(Shop()).run()      # talks over stdio
