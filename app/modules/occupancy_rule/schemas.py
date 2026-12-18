from decimal import Decimal

from pydantic import BaseModel, Field, field_validator


class OccupancyRuleCreate(BaseModel):
    contract_room_id: str
    multiplier: Decimal = Field(gt=0, max_digits=8, decimal_places=4)
    occupancy_ids: list[str] = Field(min_length=1)

    @field_validator("occupancy_ids")
    @classmethod
    def unique_ids(cls, v: list[str]) -> list[str]:
        if len(set(v)) != len(v):
            raise ValueError("occupancy_ids содержит дубликаты")
        return v


class OccupancyRuleUpdate(BaseModel):
    multiplier: Decimal | None = Field(default=None, gt=0, max_digits=8, decimal_places=4)
    occupancy_ids: list[str] | None = Field(default=None, min_length=1)
