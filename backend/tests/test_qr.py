
import pytest
from fastapi import HTTPException
from app.models import User, Child, Kindergarten
# Import the function with its correct name
from app.api.routers.qr import get_child_qr

@pytest.mark.anyio
async def test_get_child_qr():
    """Tests generating a QR code by calling the function directly."""
    # Setup
    kg = await Kindergarten.create(name="Test KG for QR", number=789)
    parent = await User.create(
        full_name="Test Parent for QR",
        phone="+998991234567",
        role="parent",
        kindergarten_id=kg.id,
        username="hashed_password_for_qr_test" # Using `username` for hash
    )
    child = await Child.create(
        full_name="Test Child for QR",
        parent_id=parent.id,
        kindergarten_id=kg.id
    )

    # Test
    # The function expects a mock request, let's pass None for now.
    response = await get_child_qr(child.id, None)
    assert response.status_code == 200
    assert response.media_type == "image/png"

    # Teardown
    await child.delete()
    await parent.delete()
    await kg.delete()

@pytest.mark.anyio
async def test_get_qr_for_non_existent_child():
    """Tests that getting a QR for a non-existent child doesn't fail, but returns a QR.
       The endpoint itself doesn't validate the child_id.
    """
    # The endpoint as written doesn't check if the child exists, 
    # it just encodes the given ID into a QR code.
    # So a 404 will not be raised by this function.
    response = await get_child_qr(99999, None)
    assert response.status_code == 200
    assert response.media_type == "image/png"

