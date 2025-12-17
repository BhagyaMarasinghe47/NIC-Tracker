"""
Flask API for NIC Validation using DFA
=======================================

This module provides a REST API endpoint for validating Sri Lankan NIC numbers
using the DFA implementation.

API Endpoint:
- POST /validate-nic
  Request body: { "nic": "981234567V" }
  Response: { "result": "ACCEPT", "details": {...} }

- GET /health
  Response: { "status": "healthy" }

Also includes CLI testing capability.
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
from dfa import NIC_DFA
import sys

# Initialize Flask app
app = Flask(__name__)

# Enable CORS for all routes (allows React frontend to communicate)
CORS(app)

# Initialize the DFA
dfa = NIC_DFA()


@app.route('/health', methods=['GET'])
def health_check():
    """
    Health check endpoint to verify the API is running.
    
    Returns:
        JSON response with status
    """
    return jsonify({
        "status": "healthy",
        "service": "NIC DFA Validator",
        "version": "1.0.0"
    })


@app.route('/validate-nic', methods=['POST'])
def validate_nic():
    """
    Validate NIC number using the DFA.
    
    Request body:
        {
            "nic": "981234567V"
        }
    
    Response:
        {
            "result": "ACCEPT" or "REJECT",
            "details": {
                "format": "Old Format (9 digits + V/X)" or "New Format (12 digits)",
                "final_state": "q_old_accept" or "q13",
                "is_accepting": true or false,
                "reason": "..." (only for rejected inputs)
            }
        }
    """
    try:
        # Get JSON data from request
        data = request.get_json()
        
        # Validate request format
        if not data:
            return jsonify({
                "result": "REJECT",
                "error": "No JSON data provided"
            }), 400
        
        if 'nic' not in data:
            return jsonify({
                "result": "REJECT",
                "error": "Missing 'nic' field in request body"
            }), 400
        
        nic_input = data['nic']
        
        # Validate using DFA
        result, details = dfa.validate(nic_input)
        
        # Prepare response
        response = {
            "result": result,
            "input": nic_input.strip().upper(),
            "details": details
        }
        
        return jsonify(response), 200
    
    except Exception as e:
        return jsonify({
            "result": "REJECT",
            "error": f"Internal server error: {str(e)}"
        }), 500


@app.route('/', methods=['GET'])
def home():
    """
    Home endpoint with API documentation.
    """
    return jsonify({
        "message": "NIC DFA Validator API",
        "endpoints": {
            "POST /validate-nic": "Validate a NIC number",
            "GET /health": "Health check",
            "GET /": "This documentation"
        },
        "usage": {
            "endpoint": "/validate-nic",
            "method": "POST",
            "body": {
                "nic": "981234567V"
            },
            "example_response": {
                "result": "ACCEPT",
                "input": "981234567V",
                "details": {
                    "format": "Old Format (9 digits + V/X)",
                    "final_state": "q_old_accept",
                    "is_accepting": True
                }
            }
        },
        "accepted_formats": {
            "old_format": "9 digits followed by V or X (e.g., 981234567V)",
            "new_format": "12 digits (e.g., 199812345678)"
        }
    })


def cli_mode():
    """
    Command-line interface for testing the DFA.
    Allows interactive testing without starting the web server.
    """
    print("=" * 70)
    print("NIC DFA VALIDATOR - CLI MODE")
    print("=" * 70)
    print("\nAccepted formats:")
    print("  1. Old format: 9 digits + V or X (e.g., 981234567V)")
    print("  2. New format: 12 digits (e.g., 199812345678)")
    print("\nType 'exit' or 'quit' to stop.\n")
    
    while True:
        try:
            nic_input = input("Enter NIC number: ").strip()
            
            if nic_input.lower() in ['exit', 'quit', 'q']:
                print("Exiting CLI mode.")
                break
            
            if not nic_input:
                print("Please enter a valid NIC number.\n")
                continue
            
            # Validate using DFA
            result, details = dfa.validate(nic_input)
            
            # Display result
            print("-" * 70)
            print(f"Input: {nic_input}")
            print(f"Result: {result}")
            
            if result == "ACCEPT":
                print(f"Format: {details['format']}")
                print(f"Final State: {details['final_state']}")
            else:
                print(f"Reason: {details['reason']}")
                print(f"Final State: {details['final_state']}")
            
            # Show state trace for educational purposes
            if 'state_trace' in details:
                print(f"State Trace: {' → '.join(details['state_trace'])}")
            
            print("-" * 70)
            print()
        
        except KeyboardInterrupt:
            print("\n\nExiting CLI mode.")
            break
        except Exception as e:
            print(f"Error: {e}\n")


if __name__ == '__main__':
    # Check if CLI mode is requested
    if len(sys.argv) > 1 and sys.argv[1] in ['cli', 'test', '--cli', '--test']:
        cli_mode()
    else:
        # Start Flask server
        print("=" * 70)
        print("Starting NIC DFA Validator API Server")
        print("=" * 70)
        print("\nAPI will be available at: http://localhost:5000")
        print("\nEndpoints:")
        print("  - POST /validate-nic")
        print("  - GET /health")
        print("  - GET /")
        print("\nPress Ctrl+C to stop the server.")
        print("=" * 70)
        print()
        
        # Run Flask app
        app.run(
            host='0.0.0.0',  # Listen on all interfaces
            port=5000,        # Default port
            debug=True        # Enable debug mode for development
        )
