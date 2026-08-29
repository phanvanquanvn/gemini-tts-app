import json
import os
from typing import List, Dict
from pathlib import Path

class Config:
    """Quản lý cấu hình ứng dụng"""
    
    def __init__(self):
        self.app_dir = Path(__file__).parent
        self.config_file = self.app_dir / "app_config.json"
        self.history_file = self.app_dir / "prompts_history.json"
        self.favorites_file = self.app_dir / "favorite_models.json"
        
        self.default_config = {
            "google_api_key": "",
            "default_voice": "vi-VN-Neural2-A",
            "default_speed": 1.0,
            "default_save_folder": str(Path.home() / "Documents" / "GeminiTTS"),
            "last_model": "gemini-2.0-flash",
            "chunk_size": 2000,  # Số từ tối đa mỗi lần gửi
        }
        
        self.load_or_create_config()
    
    def load_or_create_config(self):
        """Tải config hoặc tạo mới nếu không tồn tại"""
        if self.config_file.exists():
            try:
                with open(self.config_file, "r", encoding="utf-8") as f:
                    self.config = json.load(f)
            except:
                self.config = self.default_config.copy()
                self.save_config()
        else:
            self.config = self.default_config.copy()
            self.save_config()
    
    def save_config(self):
        """Lưu config vào file"""
        with open(self.config_file, "w", encoding="utf-8") as f:
            json.dump(self.config, f, ensure_ascii=False, indent=2)
    
    def get_api_key(self) -> str:
        """Lấy Google API key"""
        return self.config.get("google_api_key", "")
    
    def set_api_key(self, key: str):
        """Lưu Google API key"""
        self.config["google_api_key"] = key
        self.save_config()
    
    def get_prompt_history(self) -> List[str]:
        """Lấy lịch sử prompts"""
        if self.history_file.exists():
            try:
                with open(self.history_file, "r", encoding="utf-8") as f:
                    data = json.load(f)
                    return data.get("prompts", [])
            except:
                return []
        return []
    
    def add_to_history(self, prompt: str):
        """Thêm prompt vào lịch sử"""
        history = self.get_prompt_history()
        if prompt not in history:
            history.insert(0, prompt)
            history = history[:50]  # Giới hạn 50 prompts gần nhất
            with open(self.history_file, "w", encoding="utf-8") as f:
                json.dump({"prompts": history}, f, ensure_ascii=False, indent=2)
    
    def get_favorite_models(self) -> List[str]:
        """Lấy danh sách model yêu thích"""
        if self.favorites_file.exists():
            try:
                with open(self.favorites_file, "r", encoding="utf-8") as f:
                    data = json.load(f)
                    return data.get("models", [])
            except:
                return []
        return []
    
    def add_favorite_model(self, model: str):
        """Thêm model vào danh sách yêu thích"""
        favorites = self.get_favorite_models()
        if model not in favorites:
            favorites.insert(0, model)
            with open(self.favorites_file, "w", encoding="utf-8") as f:
                json.dump({"models": favorites}, f, ensure_ascii=False, indent=2)
    
    def remove_favorite_model(self, model: str):
        """Xóa model khỏi danh sách yêu thích"""
        favorites = self.get_favorite_models()
        if model in favorites:
            favorites.remove(model)
            with open(self.favorites_file, "w", encoding="utf-8") as f:
                json.dump({"models": favorites}, f, ensure_ascii=False, indent=2)
    
    def update_setting(self, key: str, value):
        """Cập nhật một cài đặt"""
        self.config[key] = value
        self.save_config()
    
    def get_setting(self, key: str, default=None):
        """Lấy giá trị một cài đặt"""
        return self.config.get(key, default)
