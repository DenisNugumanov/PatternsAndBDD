"""
Step definitions for Notes API BDD tests.
"""

from behave import given, when, then
import json
from typing import Dict, Any

from tests.factories.note_factory import NoteFactory


@given('the API server is running')
def step_api_server_running(context):
    """Verify API server is running."""
    # This is handled by environment.py
    pass


@given('a valid note payload')
def step_valid_note_payload(context):
    """Create a valid note payload."""
    context.current_note = context.note_factory.create_valid_note()
    context.current_note_data = context.current_note


@given('a note payload with empty title')
def step_note_payload_empty_title(context):
    """Create a note payload with empty title."""
    context.current_note = context.note_factory.create_note_with_empty_title()
    context.current_note_data = context.current_note


@given('a note payload with empty content')
def step_note_payload_empty_content(context):
    """Create a note payload with empty content."""
    context.current_note = context.note_factory.create_note_with_empty_content()
    context.current_note_data = context.current_note


@given('multiple notes exist in the system')
def step_multiple_notes_exist(context):
    """Create multiple notes in the system."""
    context.created_notes = []
    for i in range(3):
        note_data = context.note_factory.create_random_note()
        response = context.notes_page.create_note_from_dict(note_data)
        assert response.status_code == 200
        context.created_notes.append(response.json())


@given('a note exists with ID')
def step_note_exists_with_id(context):
    """Create a note and store its ID."""
    note_data = context.note_factory.create_valid_note()
    response = context.notes_page.create_note_from_dict(note_data)
    assert response.status_code == 200
    context.existing_note = response.json()
    context.existing_note_id = context.existing_note["id"]


@given('a valid update payload')
def step_valid_update_payload(context):
    """Create a valid update payload."""
    context.update_data = context.note_factory.create_random_note(
        title_length=15, content_length=75
    )


@when('I send a request to create the note')
def step_create_note(context):
    """Send request to create a note."""
    context.response = context.notes_page.create_note_from_dict(
        context.current_note_data
    )


@when('I send a request to get all notes')
def step_get_all_notes(context):
    """Send request to get all notes."""
    context.response = context.notes_page.get_all_notes()


@when('I send a request to get the note by that ID')
def step_get_note_by_id(context):
    """Send request to get note by ID."""
    context.response = context.notes_page.get_note_by_id(context.existing_note_id)


@when('I send a request to get a note with non-existent ID')
def step_get_note_non_existent_id(context):
    """Send request to get note with invalid ID."""
    context.response = context.notes_page.get_note_by_id(99999)


@when('I send a request to update the note by that ID')
def step_update_note_by_id(context):
    """Send request to update note by ID."""
    context.response = context.notes_page.update_note(
        context.existing_note_id,
        context.update_data["title"],
        context.update_data["content"]
    )


@when('I send a request to update a note with non-existent ID')
def step_update_note_non_existent_id(context):
    """Send request to update note with invalid ID."""
    context.response = context.notes_page.update_note(99999, "New Title", "New Content")


@when('I send a request to delete the note by that ID')
def step_delete_note_by_id(context):
    """Send request to delete note by ID."""
    context.response = context.notes_page.delete_note(context.existing_note_id)


@when('I send a request to delete a note with non-existent ID')
def step_delete_note_non_existent_id(context):
    """Send request to delete note with invalid ID."""
    context.response = context.notes_page.delete_note(99999)


@then('the response status code should be {status_code:d}')
def step_response_status_code(context, status_code):
    """Verify response status code."""
    assert context.response.status_code == status_code, \
        f"Expected status {status_code}, got {context.response.status_code}"


@then('the response should contain the note title')
def step_response_contains_title(context):
    """Verify response contains the note title."""
    response_data = context.response.json()
    assert response_data["title"] == context.current_note_data["title"], \
        f"Expected title '{context.current_note_data['title']}', got '{response_data['title']}'"


@then('the response should contain the note content')
def step_response_contains_content(context):
    """Verify response contains the note content."""
    response_data = context.response.json()
    assert response_data["content"] == context.current_note_data["content"], \
        f"Expected content '{context.current_note_data['content']}', got '{response_data['content']}'"


@then('the note should be stored in the system')
def step_note_stored(context):
    """Verify note is stored in the system."""
    response_data = context.response.json()
    note_id = response_data["id"]
    get_response = context.notes_page.get_note_by_id(note_id)
    assert get_response.status_code == 200
    stored_note = get_response.json()
    assert stored_note["title"] == context.current_note_data["title"]
    assert stored_note["content"] == context.current_note_data["content"]


@then('the response should contain an empty title')
def step_response_empty_title(context):
    """Verify response contains empty title."""
    response_data = context.response.json()
    assert response_data["title"] == ""


@then('the response should contain empty content')
def step_response_empty_content(context):
    """Verify response contains empty content."""
    response_data = context.response.json()
    assert response_data["content"] == ""


@then('the response should be an empty list')
def step_response_empty_list(context):
    """Verify response is an empty list."""
    response_data = context.response.json()
    assert isinstance(response_data, list)
    assert len(response_data) == 0


@then('the response should contain all notes')
def step_response_contains_all_notes(context):
    """Verify response contains all created notes."""
    response_data = context.response.json()
    assert isinstance(response_data, list)
    assert len(response_data) == len(context.created_notes)

    for i, expected_note in enumerate(context.created_notes):
        assert response_data[i]["title"] == expected_note["title"]
        assert response_data[i]["content"] == expected_note["content"]


@then('the response should contain the correct note data')
def step_response_correct_note_data(context):
    """Verify response contains correct note data."""
    response_data = context.response.json()
    assert response_data["id"] == context.existing_note_id
    assert response_data["title"] == context.existing_note["title"]
    assert response_data["content"] == context.existing_note["content"]


@then('the response should indicate note not found')
def step_response_note_not_found(context):
    """Verify response indicates note not found."""
    response_data = context.response.json()
    assert response_data["detail"] == "Note not found"


@then('the response should contain the updated title')
def step_response_updated_title(context):
    """Verify response contains updated title."""
    response_data = context.response.json()
    assert response_data["title"] == context.update_data["title"]


@then('the response should contain the updated content')
def step_response_updated_content(context):
    """Verify response contains updated content."""
    response_data = context.response.json()
    assert response_data["content"] == context.update_data["content"]


@then('the response should indicate note deleted')
def step_response_note_deleted(context):
    """Verify response indicates note deleted."""
    response_data = context.response.json()
    assert response_data["detail"] == "Note deleted"


@then('the note should no longer exist')
def step_note_no_longer_exists(context):
    """Verify note no longer exists in system."""
    get_response = context.notes_page.get_note_by_id(context.existing_note_id)
    assert get_response.status_code == 404