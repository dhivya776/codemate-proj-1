import os
import subprocess
import psutil
from flask import Flask, request, jsonify, render_template

# Initialize the Flask application
app = Flask(__name__)

@app.route('/')
def index():
    """Serves the main HTML page."""
    # We will create this 'index.html' file in the next step
    return render_template('index.html')

@app.route('/execute', methods=['POST'])
def execute_command():
    """Receives a command, executes it, and returns the output."""
    try:
        # Get the command from the JSON data sent by the frontend
        command = request.json['command']

        # Special handling for the 'cd' command
        if command.startswith('cd '):
            # Get the directory path from the command
            path = command.split(' ', 1)[1]
            os.chdir(path)
            # Return the new current directory
            output = f"Changed directory to: {os.getcwd()}"
            error = ""
        else:
            # Execute all other commands using subprocess
            result = subprocess.run(
                command,
                shell=True,
                capture_output=True,
                text=True,
                cwd=os.getcwd() # Run command in the current working directory
            )
            output = result.stdout
            error = result.stderr

        return jsonify({'output': output, 'error': error, 'cwd': os.getcwd()})

    except Exception as e:
        # Handle any other errors
        return jsonify({'output': '', 'error': str(e), 'cwd': os.getcwd()})
@app.route('/system-info')
def system_info():
    """Provides CPU and Memory usage."""
    cpu_usage = psutil.cpu_percent(interval=1)
    mem_usage = psutil.virtual_memory().percent
    return jsonify({'cpu': cpu_usage, 'mem': mem_usage})
if __name__ == '__main__':
    app.run(debug=True)