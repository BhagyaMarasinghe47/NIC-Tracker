"""
Deterministic Finite Automaton (DFA) for Sri Lankan NIC Validation
===================================================================

This module implements a DFA to validate the STRUCTURAL FORMAT of Sri Lankan
National Identity Card (NIC) numbers.

ACCEPTED FORMATS:
1. Old NIC: Exactly 9 digits followed by 'V' or 'X' (e.g., 981234567V)
2. New NIC: Exactly 12 digits (e.g., 199812345678)

DFA DEFINITION:
--------------
Alphabet (Σ) = {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, V, X}

States (Q):
- q0: Start state (0 characters processed)
- q1 to q9: States representing 1-9 digits processed
- q10: State representing 10 digits processed
- q11: State representing 11 digits processed
- q12: Accepting state (12 digits processed - new format)
- q_old_accept: Accepting state (9 digits + V/X - old format)
- q_reject: Reject state (invalid input)

Start State: q0
Accepting States: {q12, q_old_accept}

TRANSITION FUNCTION δ(state, symbol):
- From q0-q8: On digit → move to next state (q1-q9)
- From q9: On digit → q10, On V/X → q_old_accept
- From q10: On digit → q11
- From q11: On digit → q12 (ACCEPT)
- From q12: Any input → q_reject
- Any invalid input → q_reject
"""


class NIC_DFA:
    """
    Deterministic Finite Automaton for NIC validation.
    
    The DFA processes each character one by one and transitions between states
    according to the defined transition function.
    """
    
    def __init__(self):
        """
        Initialize the DFA with:
        - Current state set to start state (q0)
        - Define accepting states
        """
        self.current_state = 'q0'
        self.accepting_states = {'q12', 'q_old_accept'}
    
    def reset(self):
        """Reset the DFA to the start state."""
        self.current_state = 'q0'
    
    def is_digit(self, char):
        """Check if character is a digit (0-9)."""
        return char in '0123456789'
    
    def is_old_format_suffix(self, char):
        """Check if character is valid old format suffix (V or X)."""
        return char in 'VX'
    
    def transition(self, symbol):
        """
        Transition function δ(state, symbol) → new_state
        
        This is the core DFA logic that defines state transitions based on
        the current state and input symbol.
        
        Args:
            symbol: Input character from the alphabet
        """
        
        # State q0: Start state (expecting first digit)
        if self.current_state == 'q0':
            if self.is_digit(symbol):
                self.current_state = 'q1'
            else:
                self.current_state = 'q_reject'
        
        # States q1 to q8: Processing digits 2-9
        elif self.current_state in ['q1', 'q2', 'q3', 'q4', 'q5', 'q6', 'q7', 'q8']:
            if self.is_digit(symbol):
                # Move to next state (e.g., q1 → q2, q2 → q3, etc.)
                state_num = int(self.current_state[1:])
                self.current_state = f'q{state_num + 1}'
            else:
                self.current_state = 'q_reject'
        
        # State q9: 9 digits processed - branch point
        # Can either accept V/X (old format) or continue to 10th digit (new format)
        elif self.current_state == 'q9':
            if self.is_old_format_suffix(symbol):
                # Old format path: 9 digits + V/X → ACCEPT
                self.current_state = 'q_old_accept'
            elif self.is_digit(symbol):
                # New format path: continue to 10th digit
                self.current_state = 'q10'
            else:
                self.current_state = 'q_reject'
        
        # State q10: 10 digits processed (expecting 11th digit)
        elif self.current_state == 'q10':
            if self.is_digit(symbol):
                self.current_state = 'q11'
            else:
                self.current_state = 'q_reject'
        
        # State q11: 11 digits processed (expecting 12th digit)
        elif self.current_state == 'q11':
            if self.is_digit(symbol):
                self.current_state = 'q12'  # ACCEPT state (12 digits total)
            else:
                self.current_state = 'q_reject'
        
        # State q12: 12 digits processed - this is an accepting state
        # Any further input should be rejected
        elif self.current_state == 'q12':
            self.current_state = 'q_reject'
        
        # Accepting states: any further input is rejected
        elif self.current_state == 'q12' or self.current_state == 'q_old_accept':
            self.current_state = 'q_reject'
        
        # Reject state: remains in reject state
        elif self.current_state == 'q_reject':
            pass  # Stay in reject state
    
    def validate(self, nic_input):
        """
        Validate NIC number using the DFA.
        
        Process the input string character by character through the DFA
        and determine if it's accepted or rejected.
        
        Args:
            nic_input: String to validate
            
        Returns:
            tuple: (result, details)
                - result: "ACCEPT" or "REJECT"
                - details: Dictionary with validation details
        """
        # Reset DFA to start state
        self.reset()
        
        # Convert to uppercase for case-insensitive validation
        nic_input = nic_input.strip().upper()
        
        # Handle empty input
        if not nic_input:
            return "REJECT", {
                "reason": "Empty input",
                "final_state": "q0",
                "is_accepting": False
            }
        
        # Process each character through the DFA
        state_trace = [self.current_state]  # For debugging/visualization
        
        for i, char in enumerate(nic_input):
            self.transition(char)
            state_trace.append(self.current_state)
            
            # Early termination if we reach reject state
            if self.current_state == 'q_reject':
                return "REJECT", {
                    "reason": f"Invalid character '{char}' at position {i + 1}",
                    "final_state": self.current_state,
                    "is_accepting": False,
                    "state_trace": state_trace
                }
        
        # Check if final state is accepting
        is_accepting = self.current_state in self.accepting_states
        
        if is_accepting:
            format_type = "Old Format (9 digits + V/X)" if self.current_state == 'q_old_accept' else "New Format (12 digits)"
            return "ACCEPT", {
                "format": format_type,
                "final_state": self.current_state,
                "is_accepting": True,
                "state_trace": state_trace
            }
        else:
            # Determine rejection reason based on final state
            if self.current_state in ['q1', 'q2', 'q3', 'q4', 'q5', 'q6', 'q7', 'q8']:
                reason = f"Incomplete input: only {self.current_state[1:]} characters"
            elif self.current_state == 'q9':
                reason = "Incomplete: Need V/X for old format or 3 more digits for new format"
            elif self.current_state in ['q10', 'q11']:
                chars_processed = int(self.current_state[1:])
                reason = f"Incomplete new format: only {chars_processed} digits (need 12)"
            else:
                reason = "Invalid format"
            
            return "REJECT", {
                "reason": reason,
                "final_state": self.current_state,
                "is_accepting": False,
                "state_trace": state_trace
            }


# Standalone testing function
def test_dfa():
    """Test the DFA with sample inputs."""
    dfa = NIC_DFA()
    
    test_cases = [
        # Valid old format
        ("981234567V", True),
        ("981234567X", True),
        ("123456789V", True),
        ("000000000V", True),
        
        # Valid new format
        ("199812345678", True),
        ("200012345678", True),
        ("198512345678", True),
        
        # Invalid cases
        ("12345678V", False),      # Only 8 digits
        ("1234567890V", False),    # 10 digits + V
        ("98123456V", False),      # 8 digits + V
        ("9812345678", False),     # 10 digits only
        ("19981234567", False),    # 11 digits
        ("1998123456789", False),  # 13 digits
        ("981234567A", False),     # Invalid suffix
        ("98123456VV", False),     # Too many V's
        ("19981234567V", False),   # 11 digits + V
        ("abc123456V", False),     # Contains letters
        ("", False),                # Empty
        ("V981234567", False),     # V at start
    ]
    
    print("=" * 70)
    print("DFA NIC VALIDATION TESTS")
    print("=" * 70)
    
    passed = 0
    failed = 0
    
    for nic, expected in test_cases:
        result, details = dfa.validate(nic)
        actual = (result == "ACCEPT")
        status = "✓ PASS" if actual == expected else "✗ FAIL"
        
        if actual == expected:
            passed += 1
        else:
            failed += 1
        
        print(f"\nInput: '{nic}'")
        print(f"Expected: {'ACCEPT' if expected else 'REJECT'}")
        print(f"Got: {result}")
        print(f"Status: {status}")
        
        if result == "REJECT":
            print(f"Reason: {details.get('reason', 'N/A')}")
    
    print("\n" + "=" * 70)
    print(f"RESULTS: {passed} passed, {failed} failed out of {len(test_cases)} tests")
    print("=" * 70)


if __name__ == "__main__":
    test_dfa()
