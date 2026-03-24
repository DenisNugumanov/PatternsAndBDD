"""
Environment configuration for behave tests.
Sets up the test environment before and after scenarios.
"""

import subprocess
import time
import threading
import signal
import sys
import os
from typing import Optional

# Add project root to path for imports
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import requests
import uvicorn
from fastapi import FastAPI
import main as app_module


class ServerThread(threading.Thread):
    """Thread wrapper for running the FastAPI server during tests."""

    def __init__(self, host: str = "127.0.0.1", port: int = 8000):
        super().__init__()
        self.host = host
        self.port = port
        self.server = None
        self.daemon = True

    def run(self):
        """Run the uvicorn server."""
        self.server = uvicorn.Server(
            uvicorn.Config(app_module.app, host=self.host, port=self.port, log_level="error")
        )
        self.server.run()

    def stop(self):
        """Stop the server."""
        if self.server:
            self.server.should_exit = True


def before_all(context):
    """Setup before all tests."""
    context.server_thread = ServerThread()
    context.server_thread.start()

    # Wait for server to start
    time.sleep(2)

    # Reset database before tests
    context.base_url = "http://127.0.0.1:8000"

    # Initialize page object
    from tests.pages.notes_page import NotesPage
    context.notes_page = NotesPage(context.base_url)

    # Initialize factory
    from tests.factories.note_factory import NoteFactory
    context.note_factory = NoteFactory()


def before_scenario(context, scenario):
    """Reset database before each scenario."""
    # Clear the notes database
    import database as db
    db.notes_db.clear()
    db.next_id = 1


def after_all(context):
    """Cleanup after all tests."""
    if hasattr(context, 'server_thread'):
        context.server_thread.stop()