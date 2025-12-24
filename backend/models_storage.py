"""
모델 저장소 관리
JSON 파일 기반으로 모델 설정 저장
"""

import json
import os
from typing import List, Dict, Optional
from datetime import datetime
import uuid

STORAGE_FILE = "models_storage.json"


def get_storage_path() -> str:
    """저장 파일 경로 반환"""
    # backend 디렉토리 기준
    return os.path.join(os.path.dirname(__file__), STORAGE_FILE)


def load_models() -> List[Dict]:
    """저장된 모델 목록 로드"""
    storage_path = get_storage_path()
    if not os.path.exists(storage_path):
        return []
    
    try:
        with open(storage_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
            return data.get('models', [])
    except Exception as e:
        print(f"모델 로드 실패: {e}")
        return []


def save_models(models: List[Dict]) -> None:
    """모델 목록 저장"""
    storage_path = get_storage_path()
    try:
        data = {
            'models': models,
            'updated_at': datetime.now().isoformat()
        }
        with open(storage_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    except Exception as e:
        print(f"모델 저장 실패: {e}")
        raise


def add_model(
    model_type: str,
    config: Dict,
    available_models: List[str],
    verified: bool = True
) -> Dict:
    """새 모델 추가"""
    models = load_models()
    
    # 기존 모델이 있는지 확인 (같은 타입의 모델이 이미 있으면 업데이트)
    existing_index = None
    for i, model in enumerate(models):
        if model.get('type') == model_type:
            existing_index = i
            break
    
    new_model = {
        'id': str(uuid.uuid4()),
        'type': model_type,
        'config': config,
        'available_models': available_models,
        'verified': verified,
        'created_at': datetime.now().isoformat(),
        'updated_at': datetime.now().isoformat()
    }
    
    if existing_index is not None:
        # 기존 모델 업데이트
        new_model['id'] = models[existing_index]['id']
        new_model['created_at'] = models[existing_index].get('created_at', new_model['created_at'])
        models[existing_index] = new_model
    else:
        # 새 모델 추가
        models.append(new_model)
    
    save_models(models)
    return new_model


def get_all_models() -> List[Dict]:
    """모든 모델 목록 반환"""
    return load_models()


def get_model_by_id(model_id: str) -> Optional[Dict]:
    """ID로 모델 조회"""
    models = load_models()
    for model in models:
        if model.get('id') == model_id:
            return model
    return None


def delete_model(model_id: str) -> bool:
    """모델 삭제"""
    models = load_models()
    original_count = len(models)
    models = [m for m in models if m.get('id') != model_id]
    
    if len(models) < original_count:
        save_models(models)
        return True
    return False

