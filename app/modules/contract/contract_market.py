from sqlalchemy import Table, Column, String, ForeignKey
from app.shared import Base

contract_market = Table(
    "contract_market",
    Base.metadata,
    Column(
        "contract_id",
        String(26),
        ForeignKey("Contract.id", ondelete="CASCADE"),
        primary_key=True,
        nullable=False,
    ),
    Column(
        'market_id',
        String(26),
        ForeignKey("Market.id", ondelete="CASCADE"),
        primary_key=True,
        nullable=False,
    )
)
