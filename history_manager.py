import json
from datetime import datetime
import os


class HistoryManager:
    MAX_HISTORY_COUNT = 100
    
    def __init__(self, history_file="conversion_history.json"):
        self.history_file = history_file
        self.history = []
        self.load_history()
    
    def load_history(self):
        if not os.path.exists(self.history_file):
            self.history = []
            return
        
        try:
            with open(self.history_file, 'r', encoding='utf-8') as f:
                self.history = json.load(f)
            self._enforce_limit()
        except (json.JSONDecodeError, IOError):
            self.history = []
    
    def _enforce_limit(self):
        if len(self.history) > self.MAX_HISTORY_COUNT:
            self.history = self.history[:self.MAX_HISTORY_COUNT]
    
    def save_history(self):
        try:
            with open(self.history_file, 'w', encoding='utf-8') as f:
                json.dump(self.history, f, ensure_ascii=False, indent=2)
        except IOError as e:
            print(f"保存历史记录失败: {e}")
    
    def add_record(self, dec_value, bin_value, oct_value, hex_value, source="手动添加"):
        if not dec_value or dec_value in ["-", "+"]:
            return False
        
        timestamp = datetime.now().strftime("%H:%M:%S")
        
        result_text = f"十:{dec_value} 二:{bin_value} 八:{oct_value} 十六:{hex_value}"
        
        history_item = {
            "time": timestamp,
            "source": source,
            "value": dec_value,
            "bin": bin_value,
            "oct": oct_value,
            "hex": hex_value,
            "result": result_text
        }
        
        self.history.insert(0, history_item)
        self._enforce_limit()
        self.save_history()
        return True
    
    def clear_all(self):
        self.history = []
        self.save_history()
    
    def get_all_records(self):
        return self.history.copy()
    
    def get_record(self, index):
        if 0 <= index < len(self.history):
            return self.history[index]
        return None
    
    def get_count(self):
        return len(self.history)
