from sqlalchemy import Table, Column, ForeignKey, String
from app.shared import BaseModel

contract_market = Table(
    "contract_market",
    BaseModel.metadata,
    Column(
        "contract_id",
        String(26),
        ForeignKey("Contract.id", ondelete="CASCADE"),
        primary_key=True,
        nullable=False,
    ),
    Column(
        "market_id",
        String(26),
        ForeignKey("Market.id", ondelete="CASCADE"),
        primary_key=True,
        nullable=False,
    ),
)

contract_room = Table(
    "contract_room",
    BaseModel.metadata,
    Column(
        "contract_id",
        String(26),
        ForeignKey("Contract.id", ondelete="CASCADE"),
        primary_key=True,
        nullable=False,
    ),
    Column(
        "contract_room_id",
        String(26),
        ForeignKey("ContractRoom.id", ondelete="CASCADE"),
        primary_key=True,
        nullable=False,
    ),
)
