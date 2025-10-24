import hashlib
import json
from time import time
from datetime import datetime

class Blockchain:
    """
    Core Decentralized Ledger Technology (DLT) implementation.
    Uses Proof-of-Work (PoW) to secure blocks against tampering.
    """
    def __init__(self):
        self.chain = []
        self.pending_records = []
        self.difficulty = 4  # Mining difficulty: hash must start with '0000'
        # Create the genesis block (the first block)
        self.create_block(previous_hash='0', proof=100)

    # --- Proof of Work Methods ---
    def proof_of_work(self, last_proof):
        """Finds a proof number that satisfies the difficulty requirement."""
        proof = 0
        while self.valid_proof(last_proof, proof) is False:
            proof += 1
        return proof

    @staticmethod
    def valid_proof(last_proof, proof, difficulty=4):
        """Checks if a hash solution meets the required difficulty."""
        guess = f'{last_proof}{proof}'.encode()
        guess_hash = hashlib.sha256(guess).hexdigest()
        return guess_hash[:difficulty] == "0" * difficulty
    # -----------------------------

    def create_block(self, previous_hash, proof=None):
        """Creates a new Block, calculates its hash, and adds it to the chain."""
        if proof is None:
            last_block = self.get_last_block()
            last_proof = last_block['proof']
            proof = self.proof_of_work(last_proof)

        block = {
            'index': len(self.chain) + 1,
            'timestamp': datetime.fromtimestamp(time()).strftime('%Y-%m-%d %H:%M:%S'),
            'records': self.pending_records, 
            'proof': proof,  
            'previous_hash': previous_hash,
        }
        
        # Calculate the final hash of the block
        block['hash'] = self.hash(block)
        
        # Reset the current list of pending records and add the block to the chain
        self.pending_records = []
        self.chain.append(block)
        return block

    def add_record(self, record):
        """Adds a new health record (transaction) to the list of pending records."""
        self.pending_records.append(record)

    def hash(self, block):
        """Creates a SHA-256 hash of a Block dictionary."""
        # Ensure the dictionary is ordered for consistent hashes
        block_copy = block.copy()
        block_copy.pop('hash', None) 
        encoded = json.dumps(block_copy, sort_keys=True).encode()
        return hashlib.sha256(encoded).hexdigest()

    def get_last_block(self):
        """Returns the last block in the chain."""
        return self.chain[-1]

    def is_chain_valid(self, chain):
        """Verifies the integrity of the entire chain by checking hash links and PoW."""
        if not chain:
            return True
            
        last_block = chain[0]
        current_index = 1

        while current_index < len(chain):
            block = chain[current_index]
            
            # Check 1: Previous Hash linkage
            if block['previous_hash'] != self.hash(last_block):
                return False

            # Check 2: Proof of Work verification
            if not self.valid_proof(last_block['proof'], block['proof']):
                return False

            last_block = block
            current_index += 1

        return True
