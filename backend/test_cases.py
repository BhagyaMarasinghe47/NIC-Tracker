"""
Comprehensive Test Cases for NIC DFA Validator
==============================================

This module contains extensive test cases to validate the DFA implementation
for Sri Lankan NIC numbers.

Test categories:
1. Valid old format NICs (9 digits + V/X)
2. Valid new format NICs (12 digits)
3. Invalid length inputs
4. Invalid character inputs
5. Edge cases and boundary conditions
"""

from dfa import NIC_DFA


def run_test_suite():
    """
    Run comprehensive test suite for the NIC DFA validator.
    """
    dfa = NIC_DFA()
    
    # Test cases: (input, expected_result, description)
    test_cases = [
        # ====================================================================
        # VALID OLD FORMAT (9 digits + V or X)
        # ====================================================================
        ("981234567V", "ACCEPT", "Valid old format with V"),
        ("981234567X", "ACCEPT", "Valid old format with X"),
        ("123456789V", "ACCEPT", "Valid old format starting with 1"),
        ("000000000V", "ACCEPT", "Valid old format with all zeros"),
        ("999999999X", "ACCEPT", "Valid old format with all nines"),
        ("850123456V", "ACCEPT", "Valid old format from 1985"),
        ("750345678X", "ACCEPT", "Valid old format from 1975"),
        ("920567890V", "ACCEPT", "Valid old format from 1992"),
        
        # Case insensitivity tests
        ("981234567v", "ACCEPT", "Valid old format with lowercase v"),
        ("981234567x", "ACCEPT", "Valid old format with lowercase x"),
        
        # ====================================================================
        # VALID NEW FORMAT (12 digits)
        # ====================================================================
        ("199812345678", "ACCEPT", "Valid new format from 1998"),
        ("200012345678", "ACCEPT", "Valid new format from 2000"),
        ("198512345678", "ACCEPT", "Valid new format from 1985"),
        ("202301234567", "ACCEPT", "Valid new format from 2023"),
        ("000000000000", "ACCEPT", "Valid new format with all zeros"),
        ("999999999999", "ACCEPT", "Valid new format with all nines"),
        ("195001234567", "ACCEPT", "Valid new format from 1950"),
        ("210098765432", "ACCEPT", "Valid new format from 2100"),
        
        # ====================================================================
        # INVALID LENGTH - TOO SHORT
        # ====================================================================
        ("", "REJECT", "Empty string"),
        ("9", "REJECT", "Only 1 digit"),
        ("98", "REJECT", "Only 2 digits"),
        ("981", "REJECT", "Only 3 digits"),
        ("9812", "REJECT", "Only 4 digits"),
        ("98123", "REJECT", "Only 5 digits"),
        ("981234", "REJECT", "Only 6 digits"),
        ("9812345", "REJECT", "Only 7 digits"),
        ("98123456", "REJECT", "Only 8 digits"),
        ("981234567", "REJECT", "Only 9 digits (no suffix)"),
        ("9812345678", "REJECT", "Only 10 digits"),
        ("98123456789", "REJECT", "Only 11 digits"),
        
        # Invalid old format - missing suffix
        ("12345678V", "REJECT", "Old format with only 8 digits"),
        ("98123456V", "REJECT", "Old format with only 8 digits + V"),
        
        # ====================================================================
        # INVALID LENGTH - TOO LONG
        # ====================================================================
        ("9812345678901", "REJECT", "13 digits (too long)"),
        ("98123456789012", "REJECT", "14 digits (too long)"),
        ("1234567890123", "REJECT", "13 digits"),
        ("981234567VV", "REJECT", "Old format + extra V"),
        ("981234567VX", "REJECT", "Old format + both V and X"),
        ("1234567890V", "REJECT", "10 digits + V"),
        ("12345678901V", "REJECT", "11 digits + V"),
        ("123456789012V", "REJECT", "12 digits + V"),
        ("981234567V1", "REJECT", "Old format + extra digit"),
        ("1998123456781", "REJECT", "New format + extra digit"),
        
        # ====================================================================
        # INVALID CHARACTERS
        # ====================================================================
        ("98123456A", "REJECT", "Invalid suffix A"),
        ("98123456B", "REJECT", "Invalid suffix B"),
        ("98123456C", "REJECT", "Invalid suffix C"),
        ("981234567", "REJECT", "No suffix (9 digits only)"),
        ("981234567Y", "REJECT", "Invalid suffix Y"),
        ("981234567Z", "REJECT", "Invalid suffix Z"),
        ("abc123456V", "REJECT", "Contains letters in digit section"),
        ("98a234567V", "REJECT", "Contains letter in middle"),
        ("98123456!V", "REJECT", "Contains special character"),
        ("981 234567V", "REJECT", "Contains space"),
        ("981-234567V", "REJECT", "Contains hyphen"),
        ("981.234567V", "REJECT", "Contains period"),
        ("V981234567", "REJECT", "V at the beginning"),
        ("X981234567", "REJECT", "X at the beginning"),
        
        # New format with letters
        ("19981234567A", "REJECT", "New format with letter at end"),
        ("199812a45678", "REJECT", "New format with letter in middle"),
        ("19a812345678", "REJECT", "New format with letter"),
        ("ABCD12345678", "REJECT", "New format starting with letters"),
        
        # Special characters
        ("199812345678!", "REJECT", "New format with exclamation"),
        ("1998-1234-5678", "REJECT", "New format with hyphens"),
        ("1998 1234 5678", "REJECT", "New format with spaces"),
        
        # ====================================================================
        # EDGE CASES AND BOUNDARY CONDITIONS
        # ====================================================================
        ("   ", "REJECT", "Only spaces"),
        ("000000000", "REJECT", "9 zeros without suffix"),
        ("999999999", "REJECT", "9 nines without suffix"),
        ("0000000000", "REJECT", "10 zeros"),
        ("00000000000", "REJECT", "11 zeros"),
        ("0000000000V", "REJECT", "10 zeros + V"),
        ("00000000000V", "REJECT", "11 zeros + V"),
        
        # Mixed case
        ("981234567v ", "ACCEPT", "Valid with trailing space (trimmed)"),
        (" 981234567V", "ACCEPT", "Valid with leading space (trimmed)"),
        (" 981234567V ", "ACCEPT", "Valid with both spaces (trimmed)"),
        
        # Invalid format combinations
        ("V", "REJECT", "Only V"),
        ("X", "REJECT", "Only X"),
        ("VV", "REJECT", "Only VV"),
        ("12V", "REJECT", "2 digits + V"),
        ("123V", "REJECT", "3 digits + V"),
        ("1234V", "REJECT", "4 digits + V"),
        ("12345V", "REJECT", "5 digits + V"),
        ("123456V", "REJECT", "6 digits + V"),
        ("1234567V", "REJECT", "7 digits + V"),
        ("12345678V", "REJECT", "8 digits + V"),
        
        # Decimal numbers
        ("981234567.5V", "REJECT", "Contains decimal point"),
        ("1998123456.78", "REJECT", "Contains decimal point"),
        
        # Negative numbers
        ("-981234567V", "REJECT", "Negative number with V"),
        ("-199812345678", "REJECT", "Negative 12 digit number"),
        
        # ====================================================================
        # REALISTIC TEST CASES
        # ====================================================================
        # These would be actual valid NIC formats found in Sri Lanka
        ("952341234V", "ACCEPT", "Realistic old NIC from 1995"),
        ("871234567X", "ACCEPT", "Realistic old NIC from 1987"),
        ("200015678901", "ACCEPT", "Realistic new NIC from 2000"),
        ("199945678901", "ACCEPT", "Realistic new NIC from 1999"),
    ]
    
    print("=" * 80)
    print("NIC DFA VALIDATOR - COMPREHENSIVE TEST SUITE")
    print("=" * 80)
    print(f"\nTotal test cases: {len(test_cases)}\n")
    
    passed = 0
    failed = 0
    failed_tests = []
    
    for i, (nic_input, expected, description) in enumerate(test_cases, 1):
        result, details = dfa.validate(nic_input)
        
        if result == expected:
            passed += 1
            status = "✓ PASS"
            status_symbol = "✓"
        else:
            failed += 1
            status = "✗ FAIL"
            status_symbol = "✗"
            failed_tests.append((i, nic_input, expected, result, description))
        
        # Print test result
        print(f"{status_symbol} Test {i:3d}: {description}")
        print(f"           Input: '{nic_input}'")
        print(f"           Expected: {expected}, Got: {result}")
        
        if result != expected:
            print(f"           Details: {details.get('reason', 'N/A')}")
        
        print()
    
    # Summary
    print("=" * 80)
    print("TEST SUMMARY")
    print("=" * 80)
    print(f"Total: {len(test_cases)}")
    print(f"Passed: {passed} ({passed/len(test_cases)*100:.1f}%)")
    print(f"Failed: {failed} ({failed/len(test_cases)*100:.1f}%)")
    print("=" * 80)
    
    # Show failed tests if any
    if failed_tests:
        print("\nFAILED TESTS:")
        print("-" * 80)
        for test_num, nic, expected, got, desc in failed_tests:
            print(f"Test {test_num}: {desc}")
            print(f"  Input: '{nic}'")
            print(f"  Expected: {expected}, Got: {got}")
            print()
    
    return passed, failed


def run_category_tests():
    """
    Run tests organized by category for better understanding.
    """
    dfa = NIC_DFA()
    
    categories = {
        "Valid Old Format": [
            "981234567V", "981234567X", "123456789V", "000000000V",
            "999999999X", "850123456V"
        ],
        "Valid New Format": [
            "199812345678", "200012345678", "198512345678",
            "202301234567", "000000000000"
        ],
        "Invalid Length": [
            "", "9", "98123", "981234567", "9812345678",
            "9812345678901", "981234567VV"
        ],
        "Invalid Characters": [
            "98123456A", "abc123456V", "981 234567V",
            "V981234567", "199812a45678"
        ],
        "Edge Cases": [
            "   ", "V", "X", "-981234567V", "981234567.5V"
        ]
    }
    
    print("=" * 80)
    print("CATEGORY-BASED TESTING")
    print("=" * 80)
    
    for category, test_inputs in categories.items():
        print(f"\n{category}:")
        print("-" * 80)
        
        for nic in test_inputs:
            result, details = dfa.validate(nic)
            symbol = "✓" if result == "ACCEPT" else "✗"
            print(f"{symbol} '{nic}' → {result}")
        
        print()


if __name__ == "__main__":
    # Run comprehensive test suite
    passed, failed = run_test_suite()
    
    # Optionally run category tests
    print("\n\n")
    run_category_tests()
    
    # Exit with appropriate code
    exit(0 if failed == 0 else 1)
