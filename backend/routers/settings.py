from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional, List
import httpx
import os

try:
    from models_storage import add_model, get_all_models
except ImportError:
    import sys
    backend_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    sys.path.insert(0, backend_dir)
    from models_storage import add_model, get_all_models

router = APIRouter(prefix="/api/settings", tags=["settings"])


class GeminiConfig(BaseModel):
    google_api: Optional[str] = None
    google_api_key: str


class OpenAIConfig(BaseModel):
    api_key: str
    base_url: Optional[str] = None


class ClaudeConfig(BaseModel):
    api_key: str


class AzureConfig(BaseModel):
    api_key: str
    endpoint: Optional[str] = None
    api_version: str = "2024-02-15-preview"


class ConfigResponse(BaseModel):
    success: bool
    message: str
    verified: bool = False


async def get_gemini_models(api_key: str) -> tuple[bool, List[str]]:
    try:
        url = 'https://generativeai.googleapis.com/v1/models'
        headers = {'x-goog-api-key': api_key}
        async with httpx.AsyncClient(timeout=10.0) as client:
            response = await client.get(url, headers=headers)
            if response.status_code == 200:
                data = response.json()
                models = []
                if 'models' in data:
                    for model in data['models']:
                        model_name = model.get('name', '')
                        if model_name.startswith('models/gemini-'):
                            clean_name = model_name.replace('models/', '')
                            models.append(clean_name)
                return True, models
            return False, []
    except Exception as e:
        print(f"Gemini 모델 목록 조회 실패: {e}")
        return False, []


async def verify_gemini_api_key(api_key: str) -> bool:
    verified, _ = await get_gemini_models(api_key)
    return verified


async def get_openai_models(api_key: str, base_url: Optional[str] = None) -> tuple[bool, List[str]]:
    try:
        if not base_url or base_url.strip() == '':
            base_url = 'https://api.openai.com/v1'
        url = base_url.rstrip('/') + '/models'
        headers = {'Authorization': f'Bearer {api_key}'}
        async with httpx.AsyncClient(timeout=10.0) as client:
            response = await client.get(url, headers=headers)
            if response.status_code == 200:
                data = response.json()
                models = []
                if 'data' in data:
                    for model in data['data']:
                        model_id = model.get('id', '')
                        if model_id:
                            models.append(model_id)
                return True, models
            return False, []
    except Exception as e:
        print(f"OpenAI 모델 목록 조회 실패: {e}")
        return False, []


async def verify_openai_api_key(api_key: str, base_url: Optional[str] = None) -> bool:
    verified, _ = await get_openai_models(api_key, base_url)
    return verified


async def get_claude_models(api_key: str) -> tuple[bool, List[str]]:
    try:
        if not api_key or not api_key.startswith('sk-ant-'):
            return False, []
        
        models = [
            'claude-3-5-sonnet-20241022',
            'claude-3-5-sonnet-20240620',
            'claude-3-opus-20240229',
            'claude-3-sonnet-20240229',
            'claude-3-haiku-20240307'
        ]
        
        if len(api_key) > 20:
            return True, models
        return False, []
    except Exception as e:
        print(f"Claude 모델 목록 조회 실패: {e}")
        return False, []


async def verify_claude_api_key(api_key: str) -> bool:
    verified, _ = await get_claude_models(api_key)
    return verified


async def get_azure_models(api_key: str, endpoint: Optional[str], api_version: str) -> tuple[bool, List[str]]:
    try:
        if not endpoint or endpoint.strip() == '':
            return False, []
        url = f"{endpoint.rstrip('/')}/openai/models?api-version={api_version}"
        headers = {'api-key': api_key}
        async with httpx.AsyncClient(timeout=10.0) as client:
            response = await client.get(url, headers=headers)
            if response.status_code == 200:
                data = response.json()
                models = []
                if 'data' in data:
                    for model in data['data']:
                        model_id = model.get('id', '')
                        if model_id:
                            models.append(model_id)
                return True, models
            return False, []
    except Exception as e:
        print(f"Azure 모델 목록 조회 실패: {e}")
        return False, []


async def verify_azure_api_key(api_key: str, endpoint: Optional[str], api_version: str) -> bool:
    verified, _ = await get_azure_models(api_key, endpoint, api_version)
    return verified


@router.post("/add_gemini")
async def add_gemini(config: GeminiConfig):
    try:
        verified, available_models = await get_gemini_models(config.google_api_key)
        
        if not verified:
            return ConfigResponse(
                success=False,
                message="Gemini API 키 검증에 실패했습니다.",
                verified=False
            )
        
        model_config = {
            'google_api': config.google_api if config.google_api else None,
            'google_api_key': config.google_api_key
        }
        add_model('gemini', model_config, available_models, verified=True)
        
        return ConfigResponse(
            success=True,
            message=f"Gemini 모델이 성공적으로 추가되었습니다. ({len(available_models)}개 모델 사용 가능)",
            verified=True
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"설정 추가 중 오류 발생: {str(e)}")


@router.post("/add_openai")
async def add_openai(config: OpenAIConfig):
    try:
        verified, available_models = await get_openai_models(config.api_key, config.base_url)
        
        if not verified:
            return ConfigResponse(
                success=False,
                message="OpenAI API 키 검증에 실패했습니다.",
                verified=False
            )
        
        model_config = {
            'api_key': config.api_key,
            'base_url': config.base_url if config.base_url and config.base_url.strip() else None
        }
        add_model('openai', model_config, available_models, verified=True)
        
        return ConfigResponse(
            success=True,
            message=f"OpenAI 모델이 성공적으로 추가되었습니다. ({len(available_models)}개 모델 사용 가능)",
            verified=True
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"설정 추가 중 오류 발생: {str(e)}")


@router.post("/add_claude")
async def add_claude(config: ClaudeConfig):
    try:
        verified, available_models = await get_claude_models(config.api_key)
        
        if not verified:
            return ConfigResponse(
                success=False,
                message="Claude API 키 검증에 실패했습니다.",
                verified=False
            )
        
        model_config = {'api_key': config.api_key}
        add_model('claude', model_config, available_models, verified=True)
        
        return ConfigResponse(
            success=True,
            message=f"Claude 모델이 성공적으로 추가되었습니다. ({len(available_models)}개 모델 사용 가능)",
            verified=True
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"설정 추가 중 오류 발생: {str(e)}")


@router.post("/add_azure")
async def add_azure(config: AzureConfig):
    try:
        verified, available_models = await get_azure_models(config.api_key, config.endpoint, config.api_version)
        
        if not verified:
            return ConfigResponse(
                success=False,
                message="Azure OpenAI API 키 검증에 실패했습니다.",
                verified=False
            )
        
        model_config = {
            'api_key': config.api_key,
            'endpoint': config.endpoint if config.endpoint and config.endpoint.strip() else None,
            'api_version': config.api_version
        }
        add_model('azure', model_config, available_models, verified=True)
        
        return ConfigResponse(
            success=True,
            message=f"Azure OpenAI 모델이 성공적으로 추가되었습니다. ({len(available_models)}개 모델 사용 가능)",
            verified=True
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"설정 추가 중 오류 발생: {str(e)}")


@router.get("/models")
async def get_models():
    models = get_all_models()
    
    result = []
    for model in models:
        result.append({
            'id': model.get('id'),
            'type': model.get('type'),
            'name': f"{model.get('type', '').upper()} ({len(model.get('available_models', []))}개 모델)",
            'available_models': model.get('available_models', []),
            'verified': model.get('verified', False),
            'created_at': model.get('created_at'),
            'updated_at': model.get('updated_at')
        })
    
    return {"models": result}

