from flask import Flask, render_template, request, redirect, url_for, flash
import json
from blockchain import Blockchain

app = Flask(__name__)
app.secret_key = "healthchain2025_secure" 

blockchain = Blockchain()

DATA_FILE = "data.json"

def load_data():
    try:
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return {"patients": [], "doctors": []}

def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/register', methods=['GET','POST'])
def register():
    if request.method == 'POST':
        name = request.form['name']
        age = request.form['age']
        password = request.form['password']

        data = load_data()
        
        if any(p['name'].lower() == name.lower() for p in data['patients']):
            flash("Patient name already registered. Please login or use a different name.", 'error')
            return redirect(url_for('register'))

        data['patients'].append({"name": name, "age": age, "password": password})
        save_data(data)

        # --- BLOCKCHAIN INTEGRATION: MINE REGISTRATION RECORD ---
        blockchain.add_record({
            "type": "REGISTRATION", 
            "patient_name": name, 
            "details": f"Patient {name} ({age}) registered and joined the network."
        })
        
        last_hash = blockchain.hash(blockchain.get_last_block())
        new_block = blockchain.create_block(last_hash)

        flash(f"Registration successful! Your identity is secured in Block {new_block['index']} after Proof-of-Work.", 'success')
        return redirect(url_for('login'))
    return render_template('register.html')

@app.route('/login', methods=['GET','POST'])
def login():
    if request.method == 'POST':
        name = request.form['name']
        password = request.form['password']

        data = load_data()
        patient_data = next((p for p in data['patients'] if p['name'] == name and p['password'] == password), None)
        
        if patient_data:
            # Filter the blockchain to show only this patient's records for privacy
            patient_records = []
            for block in blockchain.chain:
                for record in block.get('records', []):
                    if record.get('patient_name') == name:
                        patient_records.append({
                            'block_index': block['index'],
                            'timestamp': block['timestamp'],
                            'type': record['type'],
                            'details': record['details']
                        })
                        
            return render_template('patient_dashboard.html', patient=patient_data, records=patient_records)
        
        flash("Invalid Patient Name or Password.", 'error')
        return redirect(url_for('login'))
    return render_template('login.html')

@app.route('/doctor', methods=['GET','POST'])
def doctor_login():
    if request.method == 'POST':
        name = request.form['name']
        password = request.form['password'] # Added password field for better demo

        # Simple password check for all doctors in data.json
        data = load_data()
        doctor_data = next((d for d in data['doctors'] if d['name'].lower() == name.lower() and d['password'] == password), None)

        if doctor_data: 
            # Check the integrity of the chain (SDG 16: Trust & Verification)
            is_valid = blockchain.is_chain_valid(blockchain.chain)
            
            return render_template('doctor_dashboard.html', 
                                   doctor_name=doctor_data['name'], 
                                   specialization=doctor_data['specialization'],
                                   patients=data['patients'], 
                                   chain=blockchain.chain,
                                   is_valid=is_valid)
        flash("Invalid Doctor credentials! Access Denied.", 'error')
    return render_template('doctor_dashboard.html', patients=[], chain=[])

@app.route('/add_record', methods=['POST'])
def add_record():
    patient_name = request.form['patient_name']
    diagnosis = request.form['diagnosis']
    treatment = request.form['treatment']
    doctor_name = request.form['doctor_name']

    # --- BLOCKCHAIN INTEGRATION: MINE MEDICAL RECORD ---
    blockchain.add_record({
        "type": "MEDICAL_RECORD", 
        "patient_name": patient_name, 
        "doctor": doctor_name,
        "details": f"Diagnosis: {diagnosis}, Treatment: {treatment}"
    })
    
    last_hash = blockchain.hash(blockchain.get_last_block())
    new_block = blockchain.create_block(last_hash)
    
    flash(f"New Medical Record added and sealed in Block {new_block['index']} by Dr. {doctor_name}.", 'success')
    return redirect(url_for('doctor_login', name=doctor_name, password=request.form['password']))


if __name__ == '__main__':
    # Initialize dummy records for testing the chain verification
    blockchain.add_record({"type": "DUMMY", "patient_name": "Jane Doe", "details": "Initial Checkup 2024."})
    blockchain.create_block(blockchain.hash(blockchain.get_last_block()))
    
    blockchain.add_record({"type": "DUMMY", "patient_name": "John Smith", "details": "Routine Physical."})
    blockchain.create_block(blockchain.hash(blockchain.get_last_block()))
    
    app.run(debug=True)
