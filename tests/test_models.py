"""
Tests for Pydantic models in agents.models
Validates StyleBlueprint model structure and validation.
"""
import pytest
from pydantic import ValidationError
from agents.models import StyleBlueprint

def test_style_blueprint_valid_creation():
    """Test creating a valid StyleBlueprint instance."""
    blueprint = StyleBlueprint(
        creator_name="Test Creator",
        hook_patterns=["Pattern 1", "Pattern 2"],
        tone="Casual and friendly",
        structure="Hook → Problem → Solution",
        key_phrases=["Phrase 1", "Phrase 2"],
        pacing="Fast and dynamic",
        content_themes=["Theme 1", "Theme 2"],
        engagement_tactics=["Tactic 1", "Tactic 2"]
    )
    
    assert blueprint.creator_name == "Test Creator"
    assert len(blueprint.hook_patterns) == 2
    assert blueprint.tone == "Casual and friendly"
    assert blueprint.structure == "Hook → Problem → Solution"

def test_style_blueprint_required_fields():
    """Test that required fields are enforced."""
    with pytest.raises(ValidationError) as exc_info:
        StyleBlueprint(
            hook_patterns=["Pattern 1"],
            tone="Casual"
            # Missing creator_name and structure
        )
    
    errors = exc_info.value.errors()
    error_fields = [e['loc'][0] for e in errors]
    assert 'creator_name' in error_fields
    assert 'structure' in error_fields

def test_style_blueprint_optional_fields():
    """Test that optional fields can be omitted."""
    blueprint = StyleBlueprint(
        creator_name="Test Creator",
        tone="Professional",
        structure="Linear narrative"
        # Omitting optional fields like pacing, content_themes, etc.
    )
    
    assert blueprint.creator_name == "Test Creator"
    assert blueprint.hook_patterns == []  # Default empty list
    assert blueprint.key_phrases == []
    assert blueprint.pacing is None
    assert blueprint.content_themes == []
    assert blueprint.engagement_tactics == []

def test_style_blueprint_json_serialization():
    """Test JSON serialization and deserialization."""
    blueprint = StyleBlueprint(
        creator_name="Jeff Nippard",
        hook_patterns=["Scientific question", "Study reference"],
        tone="Technical but accessible",
        structure="Hook → Explanation → Application",
        key_phrases=["Studies show that", "The science says"],
        pacing="Moderate with emphasis",
        content_themes=["Hypertrophy", "Evidence-based nutrition"],
        engagement_tactics=["Study references", "Visual demonstrations"]
    )
    
    # Serialize to dict
    blueprint_dict = blueprint.model_dump()
    assert isinstance(blueprint_dict, dict)
    assert blueprint_dict['creator_name'] == "Jeff Nippard"
    assert len(blueprint_dict['hook_patterns']) == 2
    
    # Deserialize from dict
    blueprint_restored = StyleBlueprint(**blueprint_dict)
    assert blueprint_restored.creator_name == blueprint.creator_name
    assert blueprint_restored.hook_patterns == blueprint.hook_patterns
    assert blueprint_restored.tone == blueprint.tone

def test_style_blueprint_json_string():
    """Test JSON string serialization."""
    blueprint = StyleBlueprint(
        creator_name="Test Creator",
        tone="Casual",
        structure="Simple",
        hook_patterns=["Hook 1"]
    )
    
    json_str = blueprint.model_dump_json()
    assert isinstance(json_str, str)
    assert "Test Creator" in json_str
    assert "Hook 1" in json_str

if __name__ == "__main__":
    pytest.main([__file__, "-v"])
