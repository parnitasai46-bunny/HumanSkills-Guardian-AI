"""
Memory Module for Human Skills Guardian AI.

This module manages:
1. Short-term session memory (conversation history)
2. Long-term user profile memory

Current implementation uses in-memory storage.
The interface is designed so it can later be replaced by SQLite
without changing the rest of the application.
"""

from typing import Dict, Any, List


class MemoryModule:
    """
    Handles both session memory and user profile memory.
    """

    def __init__(self):
        # Stores conversation history
        # {
        #   session_id: [
        #       {"role":"user","content":"..."},
        #       {"role":"assistant","content":"..."}
        #   ]
        # }
        self.sessions: Dict[str, List[Dict[str, str]]] = {}

        # Stores long-term profile information
        # {
        #   user_id:{
        #       "scores":...,
        #       "growth_plan":...
        #   }
        # }
        self.user_profiles: Dict[str, Dict[str, Any]] = {}

    ##########################################################
    # SESSION MEMORY
    ##########################################################

    def get_session_history(self, session_id: str) -> List[Dict[str, str]]:
        """
        Returns the conversation history for a session.
        """

        return self.sessions.get(session_id, []).copy()

    def save_message(self, session_id: str, role: str, content: str) -> None:
        """
        Saves one conversation message.
        """

        if session_id not in self.sessions:
            self.sessions[session_id] = []

        self.sessions[session_id].append(
            {
                "role": role,
                "content": content
            }
        )

    def clear_session(self, session_id: str):
        """
        Clears an existing conversation.
        """

        self.sessions[session_id] = []

    ##########################################################
    # USER PROFILE MEMORY
    ##########################################################

    def save_profile_data(self,
                          user_id: str,
                          key: str,
                          value: Any) -> None:
        """
        Saves data into the user's profile.
        """

        if user_id not in self.user_profiles:
            self.user_profiles[user_id] = {}

        self.user_profiles[user_id][key] = value

    def get_profile_data(self,
                         user_id: str) -> Dict[str, Any]:
        """
        Returns the complete user profile.
        """

        return self.user_profiles.get(user_id, {}).copy()

    ##########################################################
    # DEBUG HELPERS
    ##########################################################

    def get_all_sessions(self):
        return self.sessions

    def get_all_profiles(self):
        return self.user_profiles