import asyncio
import uuid
from types import SimpleNamespace
from unittest.mock import AsyncMock, MagicMock
import pytest
from fastapi import HTTPException
from app.routers.votes import submit_vote, compute_match, VoteType


def test_user_from_other_circle_rejected_before_lookup():
    db = MagicMock()
    db.execute = AsyncMock(return_value=MagicMock())
    db.execute.return_value.scalar_one_or_none.return_value = SimpleNamespace(circle_id=uuid.uuid4())
    payload = dict(user_id=str(uuid.uuid4()), circle_id=str(uuid.uuid4()), vote_type='like', show_id=1)
    with pytest.raises(HTTPException) as error:
        asyncio.run(submit_vote(payload, db, AsyncMock()))
    assert error.value.status_code == 403
    db.commit.assert_not_called()


def test_changed_vote_immediately_updates_result():
    db, redis = MagicMock(), AsyncMock()
    first, second, count = MagicMock(), MagicMock(), MagicMock()
    count.scalar_one.return_value = 2
    first.all.return_value = [(SimpleNamespace(vote_type=VoteType.like), "A")]
    second.all.return_value = [(SimpleNamespace(vote_type=VoteType.nope), "A")]
    db.execute = AsyncMock(side_effect=[first, count, second, count])
    show, circle = uuid.uuid4(), uuid.uuid4()
    assert asyncio.run(compute_match(show, circle, db, redis))["match_pct"] == 50
    assert not asyncio.run(compute_match(show, circle, db, redis))["is_match"]
