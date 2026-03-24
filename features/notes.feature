Feature: Note Management
  As a user of the Note Service API
  I want to manage my notes
  So that I can create, read, update, and delete my notes

  Background:
    Given the API server is running

  # Create Note Scenarios
  Scenario: Successfully create a note with valid data
    Given a valid note payload
    When I send a request to create the note
    Then the response status code should be 200
    And the response should contain the note title
    And the response should contain the note content
    And the note should be stored in the system

  Scenario: Attempt to create a note with empty title
    Given a note payload with empty title
    When I send a request to create the note
    Then the response status code should be 200
    And the response should contain an empty title

  Scenario: Attempt to create a note with empty content
    Given a note payload with empty content
    When I send a request to create the note
    Then the response status code should be 200
    And the response should contain empty content

  # Get All Notes Scenarios
  Scenario: Get all notes when no notes exist
    When I send a request to get all notes
    Then the response status code should be 200
    And the response should be an empty list

  Scenario: Get all notes when notes exist
    Given multiple notes exist in the system
    When I send a request to get all notes
    Then the response status code should be 200
    And the response should contain all notes

  # Get Note by ID Scenarios
  Scenario: Get note by valid ID
    Given a note exists with ID
    When I send a request to get the note by that ID
    Then the response status code should be 200
    And the response should contain the correct note data

  Scenario: Get note by invalid ID
    When I send a request to get a note with non-existent ID
    Then the response status code should be 404
    And the response should indicate note not found

  # Update Note Scenarios
  Scenario: Update note by valid ID
    Given a note exists with ID
    And a valid update payload
    When I send a request to update the note by that ID
    Then the response status code should be 200
    And the response should contain the updated title
    And the response should contain the updated content

  Scenario: Update note by invalid ID
    Given a valid update payload
    When I send a request to update a note with non-existent ID
    Then the response status code should be 404
    And the response should indicate note not found

  # Delete Note Scenarios
  Scenario: Delete note by valid ID
    Given a note exists with ID
    When I send a request to delete the note by that ID
    Then the response status code should be 200
    And the response should indicate note deleted
    And the note should no longer exist

  Scenario: Delete note by invalid ID
    When I send a request to delete a note with non-existent ID
    Then the response status code should be 404
    And the response should indicate note not found