# PS05 Python Web Application

A Flask website for formal verification of communication protocol sequences.

## Requirements
- Python 3.9 or newer
- Flask

## Run on Windows (VS Code terminal)
1. Extract the ZIP and open the project folder.
2. In terminal, create a virtual environment (optional but recommended):

   `python -m venv .venv`

3. Activate it:

   PowerShell: `.venv\\Scripts\\Activate.ps1`

   CMD: `.venv\\Scripts\\activate.bat`

4. Install dependency:

   `pip install -r requirements.txt`

5. Run the website:

   `python app.py`

6. Open in browser: http://127.0.0.1:5000

## Quick test sequences
Successful:
`send_request,request_received,auth_success,send_message,message_received,send_ack,ack_received,complete`

Timeout/retransmission:
`send_request,request_received,auth_success,send_message,timeout,retransmit,message_received,send_ack,ack_received,complete`

Invalid:
`send_message,ack_received`

## Features
- Flask Python backend
- Interactive browser UI
- DFA/product-state sequence validation
- BFS reachability analysis
- Unreachable states and potential deadlock reporting
- Trace visualization
- Transition table
- Timeout/retransmission demo
