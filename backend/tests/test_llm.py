"""
Tests for LLM service
"""
import pytest
from unittest.mock import AsyncMock, patch
from app.services.llm import LLMService


@pytest.fixture
def llm_service():
    return LLMService(region="us-east-1", model_id="meta.llama2-13b-chat-v1")


@pytest.mark.asyncio
async def test_generate_newscast(llm_service):
    """Test newscast generation"""
    news_items = [
        {"title": "Test News 1", "description": "Description 1"},
        {"title": "Test News 2", "description": "Description 2"},
    ]
    
    with patch.object(llm_service.client, 'invoke_model') as mock_invoke:
        mock_invoke.return_value = {
            "body": AsyncMock(read=lambda: b'{"generation": "Test newscast"}')
        }
        
        result = await llm_service.generate_newscast(news_items)
        assert result is not None


@pytest.mark.asyncio
async def test_generate_announcement(llm_service):
    """Test announcement generation"""
    with patch.object(llm_service.client, 'invoke_model') as mock_invoke:
        mock_invoke.return_value = {
            "body": AsyncMock(read=lambda: b'{"generation": "Test announcement"}')
        }
        
        result = await llm_service.generate_announcement(
            current_song="Song Name",
            artist="Artist Name"
        )
        assert result is not None
