import os
from flask import Flask, jsonify, send_file
import subprocess
import signal

app = Flask(__name__)

@app.route('/')
def index():
    return send_file('index.html')

# Dictionary to store process objects
processes = {}

@app.route('/run-chaos', methods=['POST'])
def run_chaos():
    # Inga dhaan 'Run' button click panna script trigger aagum
    # Note: Ensure the script name matches what we created (e.g., cpu_stress.py)
    # python3 might just be python on Windows
    try:
        # Starting the process and saving its reference
        process = subprocess.Popen(["python", "cpu_stress.py"])
        processes['chaos'] = process
        return jsonify({"status": "Experiment Started", "blast_radius": "2 Cores"})
    except Exception as e:
        return jsonify({"status": "Failed to Start", "error": str(e)}), 500

@app.route('/stop-chaos', methods=['POST'])
def stop_chaos():
    # Inga dhaan 'Abort' button trigger aagum
    process = processes.get('chaos')
    
    if process:
        # Terminate the process we started
        process.terminate()
        process.wait() # Wait for it to properly close
        processes.pop('chaos')
        return jsonify({"status": "Rollback Successful"})
    else:
         # Fallback to kill by name if process object isn't found
         # Warning: pkill is a Linux/Mac command. For Windows, we use taskkill.
        if os.name == 'nt': # Windows
             os.system('taskkill /F /FI "COMMANDLINE eq python cpu_stress.py*" /T')
        else: # Linux/Mac
             os.system("pkill -f cpu_stress.py")
        
        return jsonify({"status": "Rollback Executed via Fallback"})

if __name__ == '__main__':
    app.run(port=5000)
