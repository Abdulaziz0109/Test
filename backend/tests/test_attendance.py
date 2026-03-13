
import pytest
from datetime import datetime
from app.models import User, Child, Kindergarten, Club, Enrollment, Attendance

@pytest.mark.anyio
async def test_mark_attendance_logic():
    """Tests the core logic of marking attendance (get_or_create)."""
    # --- Setup Data ---
    kg = await Kindergarten.create(name="Test Bog'cha for Att", number=124)
    parent = await User.create(
        full_name="Test Ota-ona for Att",
        phone="+998998887756",
        role="parent",
        kindergarten_id=kg.id,
        username="test_hash_att_logic"
    )
    child = await Child.create(
        full_name="Test Bola for Att",
        parent_id=parent.id,
        kindergarten_id=kg.id
    )
    club = await Club.create(
        name="Test Club for Att",
        kindergarten_id=kg.id
    )
    # Use a short, valid payment_id
    enrollment = await Enrollment.create(
        child_id=child.id, 
        club_id=club.id, 
        status="active",
        payment_id="pay_att_1"
    )

    # --- Test Core Logic (get_or_create) ---
    today = datetime.now().date()
    # This simulates the main action of the mark_attendance endpoint
    att, created = await Attendance.get_or_create(
        enrollment_id=enrollment.id,
        date=today,
        defaults={"status": "present"}
    )

    assert created is True
    assert att.status == "present"

    # Test updating the status
    att.status = "absent"
    await att.save()

    updated_att = await Attendance.get(id=att.id)
    assert updated_att.status == "absent"

    # --- Teardown ---
    await att.delete()
    await enrollment.delete()
    await club.delete()
    await child.delete()
    await parent.delete()
    await kg.delete()
