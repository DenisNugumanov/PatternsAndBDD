"""
Page Object pattern implementation for Notes API.
Encapsulates all API interactions.
"""

import requests
from typing import Dict, List, Optional, Any


class NotesPage:
    """
    Page Object for Notes API endpoints.
    Handles all HTTP requests to the notes service.
    """

    def __init__(self, base_url: str = "http://127.0.0.1:8000"):
        """
        Initialize the page object with base URL.

        Args:
            base_url: Base URL of the API server
        """
        self.base_url = base_url
        self.notes_endpoint = f"{base_url}/notes"

    def create_note(self, title: str, content: str) -> requests.Response:
        """
        Create a new note.

        Args:
            title: Note title
            content: Note content

        Returns:
            Response object from the API
        """
        payload = {"title": title, "content": content}
        return requests.post(self.notes_endpoint, json=payload)

    def get_all_notes(self) -> requests.Response:
        """
        Get all notes.

        Returns:
            Response object from the API
        """
        return requests.get(self.notes_endpoint)

    def get_note_by_id(self, note_id: int) -> requests.Response:
        """
        Get a specific note by ID.

        Args:
            note_id: ID of the note to retrieve

        Returns:
            Response object from the API
        """
        return requests.get(f"{self.notes_endpoint}/{note_id}")

    def update_note(self, note_id: int, title: str, content: str) -> requests.Response:
        """
        Update an existing note.

        Args:
            note_id: ID of the note to update
            title: New title
            content: New content

        Returns:
            Response object from the API
        """
        payload = {"title": title, "content": content}
        return requests.put(f"{self.notes_endpoint}/{note_id}", json=payload)

    def delete_note(self, note_id: int) -> requests.Response:
        """
        Delete a note by ID.

        Args:
            note_id: ID of the note to delete

        Returns:
            Response object from the API
        """
        return requests.delete(f"{self.notes_endpoint}/{note_id}")

    def create_note_from_dict(self, note_data: Dict[str, Any]) -> requests.Response:
        """
        Create a note from dictionary data.

        Args:
            note_data: Dictionary containing title and content

        Returns:
            Response object from the API
        """
        return self.create_note(note_data.get("title", ""), note_data.get("content", ""))

    def assert_note_exists(self, note_id: int) -> bool:
        """
        Check if a note exists.

        Args:
            note_id: ID of the note to check

        Returns:
            True if note exists, False otherwise
        """
        response = self.get_note_by_id(note_id)
        return response.status_code == 200