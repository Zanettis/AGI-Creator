
from agents.storage import init_blueprint_table, init_scripts_table, save_blueprint, get_blueprint_by_id, list_blueprints
import uuid

def test_blueprint_persistence():
    print("Initializing tables...")
    init_blueprint_table()
    init_scripts_table()
    
    print("Tables initialized (if they didn't exist).")
    
    # Create dummy data
    creator_name = "Test Creator"
    blueprint_name = f"Test Blueprint {uuid.uuid4()}"
    description = "A test blueprint for verification."
    blueprint_json = {
        "hook_patterns": ["Hook 1", "Hook 2"],
        "tone": "Excited",
        "structure": "Listicle"
    }
    
    print(f"Saving blueprint: {blueprint_name}...")
    save_blueprint(creator_name, blueprint_name, description, blueprint_json)
    
    print("Listing blueprints to find the one we just saved...")
    blueprints = list_blueprints()
    found_bp = None
    for bp in blueprints:
        if bp.blueprint_name == blueprint_name:
            found_bp = bp
            break
            
    if found_bp:
        print(f"Blueprint found in list: ID={found_bp.id}")
        
        # Verify full retrieval
        print("Retrieving full blueprint by ID...")
        full_bp = get_blueprint_by_id(str(found_bp.id))
        
        assert full_bp is not None
        assert full_bp.blueprint_name == blueprint_name
        assert full_bp.creator_name == creator_name
        # Check JSON content
        # Note: blueprint_json might come back as dict or string depending on driver/sqlalchemy version, 
        # but agents/storage.py uses JSONB so usually it's a dict or easy to parse.
        # agents/storage.py uses json.dumps so it might be stored as jsonb.
        
        print(f"Retrieved JSON: {full_bp.blueprint_json}")
        
        # Determine if we need to parse or if it's already a dict
        import json
        retrieved_json = full_bp.blueprint_json
        if isinstance(retrieved_json, str):
            retrieved_json = json.loads(retrieved_json)
            
        assert retrieved_json['tone'] == "Excited"
        print("✅ VERIFICATION SUCCESS: Blueprint saved and retrieved correctly.")
    else:
        print("❌ VERIFICATION FAILED: Blueprint not found in list.")
        exit(1)

if __name__ == "__main__":
    test_blueprint_persistence()
